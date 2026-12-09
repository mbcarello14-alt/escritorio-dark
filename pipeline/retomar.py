"""Retoma sozinho as etapas de agentes que pararam (ex.: limite de uso do Claude) — roda a cada 4 horas.

Um vídeo em `roteiro`, `ajuste` ou `producao_json` sem mudança há mais de 2 horas é considerado parado.
Dispara no máximo 2 por rodada (o mais urgente primeiro), espaçados, para não estourar o limite de novo.
"""
from __future__ import annotations

import json
import subprocess
from datetime import datetime, timedelta, timezone

from . import estado as E

ETAPAS = {"roteiro": ("/roteiro", "enviar-roteiro"), "ajuste": ("/ajustar", "enviar-roteiro"),
          "producao_json": ("/producao", "enviar-blocos")}
PARADO = timedelta(hours=2)


def _em_andamento() -> str:
    r = subprocess.run(["gh", "run", "list", "-w", "agentes.yml", "--json", "status,displayTitle", "-L", "20"],
                       capture_output=True, text=True)
    try:
        return " ".join(json.dumps(x) for x in json.loads(r.stdout or "[]") if x["status"] in ("queued", "in_progress"))
    except Exception:
        return ""


def main(maximo: int = 2) -> None:
    from . import seguir as S
    agora = datetime.now(timezone.utc)
    if _em_andamento():
        print("já tem etapa de agentes rodando — tento na próxima rodada")
        return
    feitos = 0
    for pasta, e in E.todos_videos():   # ordenado pelo horário de publicação (o mais urgente primeiro)
        etapa = e.get("etapa")
        if etapa not in ETAPAS or feitos >= maximo:
            continue
        try:
            atual = datetime.fromisoformat(e.get("atualizado_em", "").replace("Z", "+00:00"))
        except ValueError:
            continue
        if agora - atual < PARADO:
            continue
        cmd, pos = ETAPAS[etapa]
        extra = (" — RETOMAR: a execução anterior parou no meio (limite de uso). Aproveite os arquivos que já existem "
                 "na pasta, não refaça o que já está pronto, e termine a etapa.") if etapa != "producao_json" else ""
        S.anotar("agentes.yml", comando=f"{cmd} {E.rel(pasta)}{extra}", pos=pos)
        E.salvar_estado(pasta, etapa=etapa)   # renova o atualizado_em: não dispara de novo na próxima rodada
        print(f"retomando {E.rel(pasta)} ({etapa})")
        feitos += 1


if __name__ == "__main__":
    main()
