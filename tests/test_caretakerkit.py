"""Settings published through the embedded Caretaker Kit SDK, without a Kit host."""

import json
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
import unittest

from lupa.lua54 import LuaRuntime

from test_diagnostics import HOST, SOURCE

ENGINE = r"""
os.getenv = function(name) if name == "LOCALAPPDATA" then return profile end end
shared = {}
function ModRef:GetSharedVariable(key) return shared[key] end
function ModRef:SetSharedVariable(key, value) shared[key] = value end
function FName(name) return name end
EFindName = {FNAME_Find = 0}
function StaticFindObject() end
function FindFirstOf() end
"""


class CaretakerKitTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.mod = self.root / "ue4ss/Mods/ShipNetAutomation"
        copytree(SOURCE, self.mod)
        (self.mod / "Logs").mkdir(exist_ok=True)
        self.saved = self.root / "CaretakerKit/mods/shipnetautomation/cabinet.json"

    def boot(self):
        lua = LuaRuntime(unpack_returned_tuples=True)
        lua.globals().scripts = (self.mod / "Scripts").as_posix()
        lua.globals().profile = str(self.root)
        lua.execute('package.path = scripts .. "/?.lua;" .. package.path')
        lua.execute(HOST)
        lua.execute(ENGINE)
        # Keep the declared groups so the tests can edit them the way the Kit menu does.
        lua.execute("""
            groups, specs, bound = {}, {}, {}
            local client = require("shipnet.vendor.CaretakerKitClient")
            local connect = client.connect
            function client.connect(options)
                local mod, reason = connect(options)
                if not mod then return nil, reason end
                local define, register = mod.settings.define, mod.bindings.register
                mod.settings.define = function(id, spec)
                    local group, why = define(id, spec)
                    groups[id], specs[id] = group, spec
                    return group, why
                end
                mod.bindings.register = function(action, spec)
                    bound[#bound+1] = spec.default
                    return register(action, spec)
                end
                return mod
            end
            local module = require("shipnet.caretakerkit")
            local original = module.connect
            function module.connect(owner) kit = original(owner); return kit end
        """)
        lua.execute('dofile(scripts .. "/main.lua")')
        return lua

    def test_capacity_is_a_cheat_slider_that_survives_a_restart(self):
        lua = self.boot()
        field = lua.eval("specs.cabinet.fields[1]")
        self.assertEqual(list(field.tags.values()), ["cheat"])
        self.assertEqual(field.ui.widget, "slider")
        self.assertTrue(field.ui.editable)
        self.assertEqual(list(field.ui.stops.values()), [50, 100, 200, 300, 500, 1000, 1500, 3000])
        self.assertEqual(lua.eval("kit.capacityKg()"), 50)
        self.assertFalse(self.saved.exists())
        self.assertTrue(lua.eval('groups.cabinet:set("capacityKg", 1500)'))
        self.assertEqual(lua.eval("kit.capacityKg()"), 1500)
        self.assertEqual(json.loads(self.saved.read_text(encoding="utf-8"))["capacityKg"], 1500)
        self.assertEqual(self.boot().eval("kit.capacityKg()"), 1500)

    def test_capacity_accepts_any_whole_number_within_the_limits(self):
        lua = self.boot()
        self.assertTrue(lua.eval('groups.cabinet:set("capacityKg", 1234)'))
        for rejected in ("49", "3001", "750.5", '"750"'):
            with self.subTest(value=rejected):
                self.assertFalse(lua.eval(f'groups.cabinet:set("capacityKg", {rejected}) == true'))
        self.assertEqual(self.boot().eval("kit.capacityKg()"), 1234)

    def test_unreadable_capacity_is_left_undecided(self):
        self.saved.parent.mkdir(parents=True)
        self.saved.write_text("{broken", encoding="utf-8")
        self.assertIsNone(self.boot().eval("kit.capacityKg()"))
        self.assertEqual(self.saved.read_text(encoding="utf-8"), "{broken")

    def test_developer_switch_shares_the_existing_preference(self):
        lua = self.boot()
        self.assertTrue(lua.eval('groups.developer:set("debugTools", true)'))
        self.assertTrue(lua.eval("ui.state().debugEnabled"))
        self.assertEqual((self.mod / "settings.ini").read_text(encoding="utf-8"), "debug_enabled=true\n")

    def test_window_shortcut_is_registered_once_and_released_on_unload(self):
        lua = self.boot()
        self.assertEqual(list(lua.globals().bound.values()), ["F4"])
        self.assertIsNotNone(lua.eval("buttons[Key.F4]"))
        lua.execute("ModRef.OnUnload()")
        self.assertIsNone(lua.eval('groups.cabinet:set("capacityKg", 100)')[0])

    def test_a_broken_sdk_keeps_the_plain_shortcut(self):
        (self.mod / "Scripts/shipnet/caretakerkit.lua").write_text('error("unavailable")', encoding="utf-8")
        lua = LuaRuntime(unpack_returned_tuples=True)
        lua.globals().scripts = (self.mod / "Scripts").as_posix()
        lua.globals().profile = str(self.root)
        lua.execute('package.path = scripts .. "/?.lua;" .. package.path')
        lua.execute(HOST)
        lua.execute(ENGINE)
        lua.execute('dofile(scripts .. "/main.lua"); buttons[Key.F4](); pump()')
        self.assertEqual(lua.globals().toggles, 1)

    def test_every_display_language_translates_the_whole_page(self):
        lua = self.boot()
        catalogs = lua.eval('require("shipnet.settings_text").catalogs')
        languages = {tag: dict(rows.items()) for tag, rows in catalogs.items()}
        self.assertEqual(len(languages), 14)
        for tag, rows in languages.items():
            with self.subTest(language=tag):
                self.assertEqual(rows.keys(), languages["en"].keys())
                self.assertTrue(all(rows.values()))
        self.assertEqual(languages["ru"]["windowSettings"], "Настройки лебёдки")


if __name__ == "__main__":
    unittest.main()
