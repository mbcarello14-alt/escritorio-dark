import json, os
D = os.path.dirname(os.path.abspath(__file__)) + "/"
L = lambda f: json.load(open(D + f))
a = L("blocos_a.json"); b = L("blocos_b.json"); seo = L("seo.json"); th = L("thumb.json")
blocos = (a if isinstance(a, list) else a["blocos"]) + (b if isinstance(b, list) else b["blocos"])
p = {"canal": "historia"}
p.update(seo)
p.update({"sintetico_realista": False, "musica_humor": "misterio", "thumbnail": th, "blocos": blocos})
p.setdefault("playlist", "")
json.dump(p, open(D + "producao.json", "w"), ensure_ascii=False, indent=2)
print(p["titulo"])
