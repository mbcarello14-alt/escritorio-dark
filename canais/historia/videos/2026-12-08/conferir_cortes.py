import json, os
D = os.path.dirname(os.path.abspath(__file__)) + "/"
p = json.load(open(D + "producao.json"))
c = json.load(open(D + "cortes.json"))
cortes = c if isinstance(c, list) else c.get("cortes", c)
print("chaves do 1o corte:", list(cortes[0].keys()))
for i, k in enumerate(cortes):
    print(i, "de", k.get("de"), "ate", k.get("ate"))
    try:
        (b1, c1), (b2, c2) = [(a - 1, b - 1) for a, b in (k["de"], k["ate"])]
        if b1 == b2:
            cenas = p["blocos"][b1]["cenas"][c1:c2 + 1]
        else:
            cenas = p["blocos"][b1]["cenas"][c1:]
            for b in range(b1 + 1, b2):
                cenas += p["blocos"][b]["cenas"]
            cenas += p["blocos"][b2]["cenas"][:c2 + 1]
        n = sum(len(x["narracao"].split()) for x in cenas)
        print("  cenas", len(cenas), "palavras", n, "OK" if 60 <= n <= 140 else "FORA")
        print("  ", cenas[0]["narracao"][:70], "...", cenas[-1]["narracao"][-50:])
    except Exception as e:
        print("  erro", repr(e))
