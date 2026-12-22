"""Roda o watch.py tentando modelos do Gemini em sequência (o principal vive sobrecarregado).

Uso: python3 ferramentas/watch/assistir.py "<URL>" --question "..." [--start 0:00 --end 1:00]
"""
import os
import subprocess
import sys
import time
from pathlib import Path

MODELOS = os.environ.get("WATCH_MODELOS", "gemini-3.7-flash gemini-3.5-flash-lite").split()
SCRIPT = Path(__file__).parent / "scripts" / "watch.py"

saida = ""
for modelo in [m for _ in range(2) for m in MODELOS]:   # 2 rodadas: picos de demanda passam rápido
    if saida:
        time.sleep(60)
    r = subprocess.run([sys.executable, str(SCRIPT), *sys.argv[1:]], capture_output=True, text=True,
                       env={**os.environ, "WATCH_GEMINI_MODEL": modelo, "WATCH_ENGINE": os.environ.get("WATCH_ENGINE", "gemini")})
    saida = r.stdout + r.stderr
    if "Unavailable evidence" not in saida or "Gemini service" not in saida and "no longer available" not in saida:
        break
print(saida)
