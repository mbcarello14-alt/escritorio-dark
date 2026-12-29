"""Transcreve um vídeo e procura instrução de estilo lida pela voz (uso: python ferramentas/conferir_audio.py video.mp4 saida.txt canal)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pipeline.gravacao import transcrever
from pipeline.narracao import trechos
from pipeline.comum import carregar_config

pal = transcrever(Path(sys.argv[1]))
linhas, atual, ini = [], [], None
for p in pal:
    ini = p["inicio"] if ini is None else ini
    atual.append(p["palavra"])
    if p["palavra"].rstrip().endswith((".", "?", "!")) or len(atual) > 14:
        linhas.append(f"{ini:5.1f}s {' '.join(atual)}"); atual, ini = [], None
if atual:
    linhas.append(f"{ini:5.1f}s {' '.join(atual)}")
achados = trechos(pal, "", carregar_config(sys.argv[3]))
linhas.append("\nINSTRUÇÃO LIDA: " + ("; ".join(f"{a:.1f}-{b:.1f}s “{t}”" for a, b, t in achados) if achados else "nenhuma"))
Path(sys.argv[2]).write_text("\n".join(linhas), encoding="utf-8")
print("\n".join(linhas))
