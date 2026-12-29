# MuseRock hardware plugin protocol · Draft 0.1

This draft describes the messages exchanged with a [virtual lamp](../examples/README.md). The transport, host ABI, and permission APIs for real devices are still open for discussion. The example runs offline and cannot be installed in the desktop app.

## Discovery and permissions

The [example manifest](../examples/manifest.json) declares the plugin ID, version, publisher, protocol version, device ID, capabilities, and permissions. The host should check compatibility, review status, and user consent before running a plugin. It should display only capabilities available on the connected device. The example requires an exact protocol version match.

We prioritize open-source plugins for review. To help reviewers reproduce a build, include the source commit, license, dependency list, build instructions, and file hashes. Each new build requires verification. Only approved binaries and dependencies whose hashes match the allowlist may run in the app process. A blocklist entry takes precedence. Source availability, a signature, or user consent alone cannot grant approval. Do not distribute DLLs through issues.

## Virtual lamp requests

The demo reads one UTF-8 JSON object per line from standard input and writes one response per line. Each request must contain exactly four fields. Field names are case-sensitive.

| Field | Accepted value |
| --- | --- |
| `protocol` | The string `"0.1"` |
| `requestId` | A nonblank string of up to 64 characters. Use a unique ID for each request. |
| `deviceId` | `virtual.lamp.1` |
| `command` | `lamp.get`, `lamp.on`, or `lamp.off` |

The lamp starts off. Repeating an on or off command leaves it in the requested state. See the [three sample requests](../examples/demo.jsonl).

## Responses

Each response includes the request ID and a UTC timestamp in `timestamp`. A successful response has `status` set to `confirmed` and a Boolean `power` value. A real device should report confirmation only after verifying its state. If a command was sent but the device cannot confirm it, show the state as unknown. Query the device before retrying after a disconnect.

Errors leave the lamp unchanged. The response has `status` set to `error` and a `code` of `invalid_request`, `unsupported_version`, `unknown_device`, or `unsupported_command`. If parsing fails or the request ID is invalid, `requestId` is `null`. Correct the request before retrying.

## Further discussion

Camera integrations should distinguish sending a command, receiving confirmation, finishing a recording, and verifying a download. Lighting integrations could declare supported brightness and color temperature ranges. Inform users whenever a plugin requests new permissions.

[Discuss devices and plugins](https://github.com/muserockcom/muserock-community/issues/new?template=03-plugin.yml). Share only code and protocol details you have permission to publish.
