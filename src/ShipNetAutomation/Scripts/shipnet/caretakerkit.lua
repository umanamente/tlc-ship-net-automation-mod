-- Settings and shortcut through the embedded Caretaker Kit SDK. Works without the Kit host.
local Client = require("shipnet.vendor.CaretakerKitClient")
local text = require("shipnet.settings_text")
local screen = require("shipnet.screen_text")
local M = {}

-- Slider positions. Players can type any whole number between the first and the last one.
-- Eight stops, so that Kit prints a caption under each one.
M.CAPACITY_STOPS_KG = {50, 100, 200, 300, 500, 1000, 1500, 3000}
M.DEFAULT_CAPACITY_KG = 50

local function register(mod, owner)
    if mod.ui.setIcon then assert(mod.ui.setIcon("fishing")) end
    if mod.ui.setCategory then assert(mod.ui.setCategory("salvage")) end
    local L = assert(mod.i18n.define({sourceLocale="en", catalogs=text.catalogs, picker=false,
        gameLanguage=function() return (screen.culture()) end}))

    local stops = M.CAPACITY_STOPS_KG
    local cabinet = assert(mod.settings.define("cabinet", {label=L:key("cabinet"), fields={{
        id="capacityKg", valueType="integer", default=M.DEFAULT_CAPACITY_KG,
        domain={kind="range", min=stops[1], max=stops[#stops]},
        ui={widget="slider", stops=stops, editable=true}, unit=L:key("kg"),
        label=L:key("capacity"), shortDescription=L:key("capacityShort"), description=L:key("capacityHelp"),
        tags={"cheat"},
    }}}))
    assert(mod.settings.define("developer", {label=L:key("debugTools"),
        storage={
            read=function() return {debugTools=owner.debugEnabled()} end,
            apply=function(changes) return owner.setDebug(changes.debugTools) end,
        },
        fields={{id="debugTools", label=L:key("debugTools"), type="boolean", default=false, tags={"debug"}}},
    }))

    local window = assert(mod.actions.register("settings", {
        label=L:key("windowSettings"), ownsInput=owner.ownsInput, run=owner.toggle,
    }))
    assert(mod.quickMenu.offer(window, {text="NET", background="#5C452B", foreground="#FFE1A7", direction="E"}))
    assert(mod.ui.registerPage("main", {label="Ship Net Automation", buttons={window}}))

    return {
        -- Nil while the saved value is unreadable, so a bad file never resizes a loaded cabinet.
        capacityKg=function()
            local value, status = cabinet:get("capacityKg")
            if status == "ready" then return value end
        end,
        bind=function(shortcut) return mod.bindings.register(window, {default=shortcut}) end,
        disconnect=function() mod:disconnect() end,
    }
end

function M.connect(owner)
    local mod = assert(Client.connect({modId="shipnetautomation", modName="Ship Net Automation", modVersion=owner.version}))
    local ok, result = pcall(register, mod, owner)
    if not ok then mod:disconnect(); error(result, 0) end
    return result
end

return M
