"""Check the unversioned recipe, research and power layouts used by Voyage 0.12."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from build_construction import check_winch_schema
from construction_packages import ADVANCED, BASIC
from construction_power import socket_view


class ConstructionSchemaTests(unittest.TestCase):
    def test_rejects_pre_012_property_slots_before_writing_packages(self):
        def field(name, kind):
            return {"name": name, "type": kind + "Property"}

        drop = [field("RenderAsset", "SoftObject"), field("FarProxyMesh", "SoftObject"),
                field("PhysicalMaterialOverride", "SoftObject")]
        skill = [field("Properties", "Map"), field("Unlock", "Struct")]
        socket = [None, None, field("SocketId", "UInt32"), *([None] * 6),
                  field("bAllowMountedCable", "Bool"), field("OwningModule", "Name")]
        objects = {"/Script/Voyage." + name: {"properties": properties} for name, properties in (
            ("VoyageItemDropVariation", drop), ("VoyageSkill", skill), ("ModuleSocketComponent", socket))}
        check_winch_schema(objects)
        for properties, index in ((drop, 1), (skill, 0), (socket, 9)):
            missing = properties.pop(index)
            with self.subTest(field=missing["name"]), self.assertRaisesRegex(ValueError, missing["name"]):
                check_winch_schema(objects)
            properties.insert(index, missing)
        socket[2]["name"] = "SocketID"
        with self.assertRaisesRegex(ValueError, "SocketId"):
            check_winch_schema(objects)

    def test_renamed_socket_field_keeps_both_template_ids(self):
        template = {"Data": [
            {"Name": "SocketId", "Value": 1}, {"Name": "bAutoInitialize", "Value": False},
            {"Name": "Port", "Value": []}, {"Name": "RelativeLocation", "Value": [{"Value": {}}]},
            {"Name": "RelativeRotation", "Value": [{"Value": {}}]},
            {"Name": "DataAsset", "Value": {"AssetPath": {"AssetName": "DA_Socket_ElectricData"}}},
        ]}
        for variant, expected in ((BASIC, 297684830), (ADVANCED, 1353611600)):
            with self.subTest(variant=variant.title):
                view = socket_view(template, variant)
                self.assertEqual(view["SocketId"]["Value"], expected)
                self.assertTrue(view["bAutoInitialize"]["Value"])
                self.assertNotIn("SocketID", view)
