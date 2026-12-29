import json
import unittest
from pathlib import Path
from lamp import Lamp

ROOT = Path(__file__).parent
DEMO = (ROOT / "demo.jsonl").read_text(encoding="utf8").splitlines()


class TestLamp(unittest.TestCase):
    def test_sequence(self):
        lamp = Lamp()
        replies = [lamp.send(line) for line in DEMO]
        self.assertEqual([x["power"] for x in replies], [True, True, False])
        self.assertEqual([x["requestId"] for x in replies], ["1", "2", "3"])

    def test_manifest(self):
        manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf8"))
        self.assertEqual(manifest["permissions"], [])
        for line in DEMO:
            msg = json.loads(line)
            self.assertEqual(manifest["deviceId"], msg["deviceId"])
            self.assertEqual(manifest["protocol"], msg["protocol"])
            self.assertIn(msg["command"], manifest["capabilities"])

    def test_rejected_requests_leave_state_unchanged(self):
        lamp = Lamp()
        self.assertEqual(lamp.send("{")["code"], "invalid_request")
        for k, code in [("protocol", "unsupported_version"), ("deviceId", "unknown_device"),
                        ("command", "unsupported_command"), ("other", "invalid_request")]:
            msg = json.loads(DEMO[0])
            msg[k] = "unknown"
            self.assertEqual(lamp.send(json.dumps(msg))["code"], code)
            self.assertFalse(lamp.power)

    def test_repeated_on(self):
        lamp = Lamp()
        for _ in range(2):
            self.assertTrue(lamp.send(DEMO[0])["power"])
