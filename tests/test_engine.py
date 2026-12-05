import tempfile
import unittest
from pathlib import Path
from despear.engine import apply, restore, sanitize_serial


class FakeADB:
    def __init__(self):
        self.serial = "ABC123"
        self.states = {"com.example.promo": "enabled", "com.example.other": "disabled"}
    def require_device(self):
        return self.serial
    def property(self, name):
        return {"ro.product.manufacturer": "Motorola", "ro.product.model": "Fake",
                "ro.build.version.release": "15", "ro.build.version.sdk": "35",
                "ro.build.fingerprint": "test/build"}.get(name, "")
    def package_state(self, package):
        return self.states.get(package, "absent")
    def system_packages(self):
        return set(self.states)
    def enabled_setting(self, package):
        return 0 if self.states[package] == "enabled" else 3
    def restore_setting(self, package, original):
        self.states[package] = "enabled"
    def set_disabled(self, package):
        self.states[package] = "disabled"
    def restore_state(self, package, original):
        self.states[package] = original


class EngineTests(unittest.TestCase):
    def test_sanitize_serial(self):
        self.assertEqual(sanitize_serial("192.168.0.1:5555"), "192_168_0_1_5555")

    def test_apply_and_restore(self):
        adb = FakeADB()
        catalog = [{"id": "com.example.promo", "risk": "low"}]
        with tempfile.TemporaryDirectory() as tmp:
            folder, result = apply(adb, ["com.example.promo"], catalog, Path(tmp))
            self.assertEqual(adb.states["com.example.promo"], "disabled")
            self.assertEqual(result["packages"][0]["result"], "disabled")
            restored = restore(adb, folder / "transaction.json", [{"id": "com.example.promo", "risk": "low"}])
            self.assertEqual(adb.states["com.example.promo"], "enabled")
            self.assertEqual(restored["packages"][0]["result"], "restored")

    def test_unknown_package_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                apply(FakeADB(), ["com.example.unsafe"], [], Path(tmp))

    def test_other_device_firmware_rejected(self):
        adb = FakeADB()
        with tempfile.TemporaryDirectory() as tmp:
            folder, _ = apply(adb, ["com.example.promo"],
                              [{"id": "com.example.promo", "risk": "low"}], Path(tmp))
            adb.serial = "OTHER"
            with self.assertRaises(Exception):
                restore(adb, folder / "transaction.json", [{"id": "com.example.promo", "risk": "low"}])

    def test_interrupted_transaction(self):
        import json
        adb = FakeADB()
        catalog = [{"id": "com.example.promo", "risk": "low"}]
        with tempfile.TemporaryDirectory() as tmp:
            folder, record = apply(adb, ["com.example.promo"], catalog, Path(tmp))
            record["packages"][0]["result"] = "attempting"
            path = folder / "transaction.json"
            path.write_text(json.dumps(record))
            restore(adb, path, catalog)
            self.assertEqual(adb.states["com.example.promo"], "enabled")

    def test_non_system_rejected(self):
        adb = FakeADB()
        adb.system_packages = lambda: set()
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                apply(adb, ["com.example.promo"], [{"id": "com.example.promo", "risk": "low"}], Path(tmp))

if __name__ == "__main__":
    unittest.main()
