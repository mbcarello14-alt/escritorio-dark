"""Piloto automático: dispara as próximas etapas que o bot anotou nesta execução (regra do Miguel, 04/12/2026).

O bot grava em $RUNNER_TEMP/seguir.txt uma linha por etapa: workflow.yml<TAB>{json dos inputs}.
Este passo roda DEPOIS do "Salvar" (o estado já está no repositório) e chama `gh workflow run`.
"""
from __future__ import annotations

import json
import os
import subprocess
import time
from pathlib import Path

from .comum import log


def arquivo() -> Path:
    return Path(os.environ.get("RUNNER_TEMP", "/tmp")) / "seguir.txt"


def anotar(workflow: str, **inputs) -> None:
    with arquivo().open("a", encoding="utf-8") as f:
        f.write(f"{workflow}\t{json.dumps(inputs, ensure_ascii=False)}\n")
    log.info("piloto automático: depois roda %s %s", workflow, inputs)


def ligado() -> bool:
    from .comum import carregar_config
    try:
        return bool(carregar_config("geral").get("autopiloto"))
    except Exception:
        import yaml
        from .comum import RAIZ
        return bool(yaml.safe_load((RAIZ / "pipeline" / "config" / "geral.yaml").read_text()).get("autopiloto"))


def main() -> None:
    arq = arquivo()
    if not arq.exists():
        return
    linhas = [l for l in arq.read_text(encoding="utf-8").splitlines() if l.strip()]
    for i, linha in enumerate(linhas):
        wf, js = linha.split("\t", 1)
        cmd = ["gh", "workflow", "run", wf]
        for k, v in json.loads(js).items():
            cmd += ["-f", f"{k}={v}"]
        r = subprocess.run(cmd, capture_output=True, text=True)
        print(("✅ " if r.returncode == 0 else "❌ ") + " ".join(cmd[3:]) + ("" if r.returncode == 0 else " " + r.stderr[-300:]))
        if i < len(linhas) - 1:
            time.sleep(90)   # espalha as etapas para não estourar o limite de uso de uma vez
    arq.unlink()


if __name__ == "__main__":
    main()
