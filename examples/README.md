# 虚拟摄影灯 · Virtual lamp

Python 3.9+，仅标准库。在仓库根目录运行。无需安装 MuseRock、连接硬件或开启蓝牙。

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
