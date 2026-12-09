"""Lê a curva de retenção do metricas.json com o retention.py da skill yt-retention (hook leak, quedas e "slide").

  python -m pipeline.retencao canais/historia/videos/2026-11-23 [janela]
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

from .comum import RAIZ


def main() -> None:
    pasta = Path(sys.argv[1])
    pasta = pasta if pasta.is_absolute() else RAIZ / pasta
    d = json.loads((pasta / "metricas.json").read_text(encoding="utf-8"))
    janelas = d.get("janelas", {})
    jan = sys.argv[2] if len(sys.argv) > 2 else max(janelas, key=int, default=None)
    if not jan or not janelas.get(jan, {}).get("retencao"):
        print("sem curva de retenção ainda (o YouTube só libera com algumas visualizações)")
        return
    j = janelas[jan]
    m = j.get("metricas", {})
    dur = None
    if m.get("averageViewDuration") and m.get("averageViewPercentage"):
        dur = float(m["averageViewDuration"]) / (float(m["averageViewPercentage"]) / 100)
    with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
        for x, y in j["retencao"]:
            f.write(f"{x * 100:.2f},{min(float(y), 1.5) * 100:.2f}\n")
    cmd = [sys.executable, str(RAIZ / ".claude" / "skills" / "yt-retention" / "retention.py"), f.name]
    if dur:
        cmd += ["--duration", f"{dur:.0f}"]
    print(f"Janela de {jan} dias · {m.get('views', '?')} views · duração estimada {dur:.0f}s" if dur else f"Janela de {jan} dias")
    print(subprocess.run(cmd, capture_output=True, text=True).stdout)


if __name__ == "__main__":
    main()
