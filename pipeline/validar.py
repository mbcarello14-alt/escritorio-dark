"""Confere se o producao.json segue o CONTRATO.md antes de gastar tempo renderizando.

Uso: python -m pipeline.validar canais/<canal>/videos/<pasta>
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

TIPOS = {
    "imagem": ["busca"], "ilustracao": ["cena"], "cartao": ["titulo"], "numero": ["valor"], "citacao": ["texto"],
    "lista": ["titulo", "itens"], "mapa_mental": ["mapa", "revelar"], "comparacao": ["esquerda", "direita"],
    "mapa_animado": ["regiao"], "contador": ["ate"], "linha_tempo": ["eventos"], "grafico": ["grafico", "titulo"], "cena_animada": ["cenario", "personagens"],
}


def validar(prod: dict, rigoroso: bool = True) -> list[str]:
    """rigoroso=False (motor): as regras de quantidade de animação viram só aviso."""
    erros = []
    for campo in ("canal", "titulo", "descricao", "tags", "thumbnail", "blocos"):
        if campo not in prod:
            erros.append(f"falta o campo '{campo}'")
    if erros:
        return erros
    if len(prod["titulo"]) > 100:
        erros.append("título passa de 100 caracteres")
    if len(prod["descricao"]) > 4500:
        erros.append("descrição passa de 4500 caracteres (o motor ainda acrescenta capítulos e créditos)")
    if any(c in prod["titulo"] + prod["descricao"] for c in "<>"):
        erros.append("título/descrição não podem ter '<' ou '>' (o YouTube recusa)")
    if sum(len(t) for t in prod["tags"]) > 450:
        erros.append("tags somam mais de 450 caracteres")
    th = prod["thumbnail"]
    if not th.get("texto") or len(th["texto"].split()) > 5:
        erros.append("thumbnail.texto deve ter de 1 a 5 palavras")
    if th.get("layout", "direita") not in ("esquerda", "direita", "centro", "topo"):
        erros.append("thumbnail.layout deve ser esquerda, direita ou centro")
    alt = th.get("alternativa")
    if alt is not None and (not isinstance(alt, dict) or not alt.get("texto") or len(alt["texto"].split()) > 5):
        erros.append("thumbnail.alternativa precisa de texto com 1 a 5 palavras")
    total_cenas, palavras = 0, 0
    for i, b in enumerate(prod["blocos"], 1):
        if not b.get("cenas"):
            erros.append(f"bloco {i} sem cenas")
            continue
        for j, c in enumerate(b["cenas"], 1):
            total_cenas += 1
            onde = f"bloco {i}, cena {j}"
            if not c.get("narracao", "").strip():
                erros.append(f"{onde}: narração vazia")
            palavras += len(c.get("narracao", "").split())
            v = c.get("visual") or {}
            t = v.get("tipo")
            if t not in TIPOS:
                erros.append(f"{onde}: visual.tipo inválido ({t})")
                continue
            for req in TIPOS[t]:
                if req not in v:
                    erros.append(f"{onde}: visual '{t}' precisa de '{req}'")
            from .animar import erros_cena
            erros += erros_cena(v, onde)
            if t == "mapa_mental" and isinstance(v.get("mapa"), dict):
                n = len(v["mapa"].get("ramos", []))
                if not 1 <= n <= 6:
                    erros.append(f"{onde}: mapa precisa de 1 a 6 ramos")
                if not 0 <= int(v.get("revelar", 0)) <= n:
                    erros.append(f"{onde}: 'revelar' fora do intervalo 0..{n}")
    if total_cenas < 3:
        erros.append("vídeo com menos de 3 cenas")
    if rigoroso:
        erros += _erros_animacao(prod)
    return erros


ANIMADOS = ("cena_animada", "mapa_animado", "grafico", "linha_tempo")
TEXTO = ("cartao", "lista", "comparacao", "citacao", "numero", "contador")


def _erros_animacao(prod: dict) -> list[str]:
    """Regra do Miguel (21/12): vídeo dos canais ilustrados tem que ser animado de verdade."""
    try:
        from .comum import carregar_config
        est = carregar_config(prod["canal"])["estilo"]
    except Exception:
        return []
    if not est.get("animado") or est.get("modo") == "quadro_branco":
        return []
    vis = [c.get("visual") or {} for b in prod["blocos"] for c in b.get("cenas", [])]
    if len(vis) < 10:
        return []
    n = len(vis)
    conta = lambda tipos: sum(v.get("tipo") in tipos for v in vis)
    erros = []
    if conta(ANIMADOS) < 0.6 * n:
        erros.append(f"pouca animação: {conta(ANIMADOS)} de {n} cenas animadas (mínimo 60%: cena_animada, mapa_animado, grafico, linha_tempo). Troque ilustrações com gente por cena_animada e lugares por mapa_animado")
    if conta(("cena_animada",)) < 0.4 * n:
        erros.append(f"poucos bonecos: {conta(('cena_animada',))} de {n} cenas são cena_animada (mínimo 40%)")
    if conta(TEXTO):
        erros.append(f"{conta(TEXTO)} cena(s) de texto ou número em tela cheia (cartao/lista/comparacao/citacao/numero/contador): proibido nos canais ilustrados")
    dados = conta(("grafico", "linha_tempo"))
    if dados > max(2, round(0.08 * n)):
        erros.append(f"{dados} gráficos/linhas do tempo: no máximo {max(2, round(0.08 * n))} (8% das cenas) — guarde para os números e datas que importam")
    paradas = sum(v.get("tipo") in ("ilustracao", "imagem") and not any(v.get(k) for k in ("particulas", "neblina", "luzes", "impacto"))
                  for v in vis)
    if paradas:
        erros.append(f"{paradas} ilustração(ões)/imagem(ns) sem nada vivo: ponha particulas, neblina ou luzes em toda imagem")
    return erros


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    arq = Path(sys.argv[1]) / "producao.json"
    try:
        prod = json.loads(arq.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise SystemExit(f"ERRO: não achei {arq}")
    except json.JSONDecodeError as e:
        raise SystemExit(f"ERRO: JSON inválido em {arq}: {e}")
    erros = validar(prod)
    if erros:
        print("ERROS no producao.json:\n- " + "\n- ".join(erros))
        sys.exit(1)
    cenas = sum(len(b["cenas"]) for b in prod["blocos"])
    palavras = sum(len(c["narracao"].split()) for b in prod["blocos"] for c in b["cenas"])
    print(f"OK: {cenas} cenas, {palavras} palavras (~{palavras / 150:.1f} min de narração)")


if __name__ == "__main__":
    main()
