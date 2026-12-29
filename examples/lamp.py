"""Offline draft. No hardware, file access or network."""
import json
import sys
from datetime import datetime, timezone


class Lamp:
    def __init__(self):
        self.power = False

    def send(self, line):
        try:
            msg = json.loads(line)
        except ValueError:
            msg = None
        if not isinstance(msg, dict):
            msg = {}
        key = msg.get("requestId")
        if not isinstance(key, str) or not key.strip() or len(key) > 64:
            key = None
        result = dict(requestId=key, timestamp=datetime.now(timezone.utc).isoformat())
        if not key or set(msg) != {"protocol", "requestId", "deviceId", "command"}:
            code = "invalid_request"
        elif msg["protocol"] != "0.1":
            code = "unsupported_version"
        elif msg["deviceId"] != "virtual.lamp.1":
            code = "unknown_device"
        elif msg["command"] not in ("lamp.get", "lamp.on", "lamp.off"):
            code = "unsupported_command"
        else:
            if msg["command"] != "lamp.get":
                self.power = msg["command"] == "lamp.on"
            return dict(result, status="confirmed", power=self.power)
        return dict(result, status="error", code=code)


if __name__ == "__main__":
    lamp = Lamp()
    for line in sys.stdin:
        print(json.dumps(lamp.send(line)), flush=True)
