# Virtual lamp

Run the following commands from the repository root with Python 3.9 or later. The demo uses only the standard library. You can run it without MuseRock, Bluetooth, or a physical lamp.

Windows PowerShell

```powershell
Get-Content examples/demo.jsonl | python -X utf8 examples/lamp.py
python -m unittest discover -s examples
```

macOS / Linux

```sh
python3 examples/lamp.py < examples/demo.jsonl
python3 -m unittest discover -s examples
```

The demo switches a virtual lamp on, reads its state, then switches it off. Expect three confirmed responses with power values true, true, false. No real device is accessed. [Protocol](../protocol/README.md)
