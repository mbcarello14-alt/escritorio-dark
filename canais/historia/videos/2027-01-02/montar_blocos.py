"""Gera blocos.json e 06-storyboard.md a partir de roteiro.json (a narração é só recortada, nunca redigitada).

Cada cena é (fim, visual): `fim` é o trecho final da cena dentro do texto do bloco; None = o resto do bloco.
Uso: python canais/historia/videos/2027-01-02/montar_blocos.py
"""
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]


# ------------------------------------------------------------------ atalhos de visual
def P(fig, x, *acoes, **kw):
    """Boneco. Ação: 'nome', 'nome@em', 'nome@em-ate', 'entra<esquerda@0-.3', 'sai>direita@.6', 'anda=0.6@.2-.7'."""
    lista = []
    for s in acoes:
        nome, _, tempo = s.partition("@")
        a = {}
        for sep, campo in (("<", "de"), (">", "para"), ("=", "x")):
            if sep in nome:
                nome, val = nome.split(sep)
                a[campo] = float(val) if campo == "x" else val
        a = {"acao": nome, **a}
        if tempo:
            em, _, ate = tempo.partition("-")
            a["em"] = float(em)
            if ate:
                a["ate"] = float(ate)
        lista.append(a)
    return {"figurino": fig, "x": x, "olha": "direita" if x < 0.5 else "esquerda", **kw, "acoes": lista}


def _extra(v, ti, sub, peq, part, imp, mov, neb=False, luz=None):
    if ti:
        v["titulo_inferior"] = {"titulo": ti, "subtitulo": sub} if sub else {"titulo": ti}
        if peq:
            v["titulo_inferior"]["pequeno"] = True
    if part:
        v["particulas"] = part
    if neb:
        v["neblina"] = True
    if luz:
        v["luzes"] = [{"x": a, "y": b, "raio": r} for a, b, r in luz]
    if imp:
        v["impacto"] = True
    if mov:
        v["movimento"] = mov
    return v


def C(cen, chars, ti=None, sub=None, peq=False, part=None, imp=False, mov="zoom_in", neb=False, luz=None):
    v = {"tipo": "cena_animada", "cenario": CEN[cen], "personagens": chars}
    return _extra(v, ti, sub, peq, part, imp, mov, neb, luz)


def M(reg, ti=None, sub=None, peq=False, cid=(), rot=(), rotas=(), areas=(), paises=(), cam=None, part=None, imp=False):
    v = {"tipo": "mapa_animado", "regiao": reg}
    if cam:
        v["camera_para"] = cam
    if paises:
        v["paises"] = list(paises)
    if areas:
        v["areas"] = list(areas)
    if cid:
        v["cidades"] = list(cid)
    if rotas:
        v["rotas"] = list(rotas)
    if rot:
        v["rotulos"] = list(rot)
    return _extra(v, ti, sub, peq, part, imp, None)


def I(cena, reserva, part="poeira", ti=None, sub=None, peq=True, mov="zoom_in", neb=False, luz=None, imp=False):
    v = {"tipo": "ilustracao", "cena": cena, "busca_reserva": reserva}
    return _extra(v, ti, sub, peq, part, imp, mov, neb, luz)


def A(busca, part="poeira", ti=None, sub=None, peq=True, mov="zoom_in"):
    v = {"tipo": "imagem", "busca": busca}
    return _extra(v, ti, sub, peq, part, False, mov)


def cid(nome, destaque=False, em=None, lado=None):
    lon, lat = LUG[nome]
    d = {"nome": nome, "lon": lon, "lat": lat}
    if destaque:
        d["destaque"] = True
    if em is not None:
        d["em"] = em
    if lado:
        d["lado"] = lado
    return d


def rota(*nomes, carga="navio", em=None, dur=None):
    d = {"pontos": [list(LUG[n]) if isinstance(n, str) else list(n) for n in nomes]}
    if carga:
        d["carga"] = carga
    if em is not None:
        d["em"] = em
    if dur:
        d["duracao"] = dur
    return d


def rt(texto, lon, lat, tipo="destaque", em=None):
    d = {"texto": texto, "lon": lon, "lat": lat, "tipo": tipo}
    if em is not None:
        d["em"] = em
    return d


def area(pontos, cor, rotulo=None, em=None):
    d = {"pontos": pontos, "cor": cor}
    if rotulo:
        d["rotulo"] = rotulo
    if em is not None:
        d["em"] = em
    return d


def pais(nomes, cor, rotulo=None, em=None):
    d = {"nomes": nomes.split(","), "cor": cor}
    if rotulo:
        d["rotulo"] = rotulo
    if em is not None:
        d["em"] = em
    return d


LUG = {
    "Messina": (15.55, 38.19), "Gênova": (8.93, 44.41), "Veneza": (12.33, 45.44), "Marselha": (5.37, 43.30),
    "Constantinopla": (28.97, 41.01), "Alexandria": (29.9, 31.2), "Caffa": (35.38, 45.03), "Tana": (39.4, 47.1),
    "Piacenza": (9.69, 45.05), "Issyk-Kul": (77.3, 42.45), "Burana": (75.25, 42.75), "Estrasburgo": (7.75, 48.58),
    "Florença": (11.25, 43.77), "Siena": (11.33, 43.32), "Milão": (9.19, 45.46), "Pisa": (10.40, 43.72),
    "Avignon": (4.81, 43.95), "Túnis": (10.18, 36.8), "Cairo": (31.24, 30.04), "Paris": (2.35, 48.86),
    "Genebra": (6.14, 46.2), "Châtel": (6.84, 46.27), "Basileia": (7.59, 47.56), "Freiburg": (7.85, 47.99),
    "Gibraltar": (-5.35, 36.14), "Moscou": (37.6, 55.75), "Londres": (-0.12, 51.5), "Ragusa": (18.09, 42.65),
    "Santos": (-46.33, -23.96), "Rio de Janeiro": (-43.2, -22.9), "Tournai": (3.39, 50.6),
}

HORDA = [[28, 46], [33, 52], [50, 56], [62, 50], [55, 44], [47, 43], [40, 45.5], [36, 47.5], [30, 46.5]]
MAR_NEGRO = [28, 39, 43, 49]

# cenários (lugar sem gente). Reaproveitados com bonecos e enquadramentos diferentes.
CEN = {
    "cidade": "a medieval European town square with timber houses at dusk, 14th century",
    "rua": "a narrow muddy medieval Italian street with closed shutters, 1348",
    "cais": "a medieval Mediterranean stone harbor with wooden galleys moored, 1347",
    "cais_noite": "a medieval harbor at night with torches and dark ships, 1347",
    "frade": "a candlelit monastery scriptorium with a writing desk, medieval Sicily",
    "atelie": "a plain history study room with old maps and books on wooden shelves",
    "florenca": "a Florence piazza with a cathedral under construction, 1348",
    "quarto": "a dim medieval bedroom with a wooden bed and a single candle",
    "montanha": "a green mountain valley in Central Asia with snowy peaks and a caravan road, 14th century",
    "cemiterio": "a small ancient cemetery with carved stone markers beside a blue mountain lake in Central Asia",
    "lab": "a modern genetics laboratory with microscopes and test tubes",
    "caffa": "the high stone walls of a medieval trading port on the Black Sea coast",
    "acampamento": "a medieval Mongol army camp with round felt tents on the steppe outside a walled city",
    "cartorio": "a medieval Italian notary office with parchments, inkwell and arched window",
    "mercado": "a medieval grain market with sacks of wheat and wooden stalls",
    "celeiro": "the dark wooden cargo hold of a medieval ship filled with grain sacks",
    "conselho": "a medieval city council chamber with a long wooden table and tall windows",
    "campo_chuva": "a flooded wheat field under heavy grey clouds, medieval southern Europe",
    "doge": "a grand medieval Venetian hall overlooking the lagoon",
    "esgoto": "a dark medieval cellar with barrels, straw and rat holes",
    "lar": "a humble medieval family home interior with a shared bed, blankets and hearth",
    "valas": "a quiet field behind a medieval church with freshly turned earth and wooden crosses, 1348",
    "siena": "the unfinished giant cathedral facade wall in Siena under a golden evening sky",
    "biblioteca": "a quiet 14th century study with a large manuscript open on a lectern, candlelight",
    "tunis": "a sunlit courtyard in medieval Tunis with arches and tiles, 14th century",
    "cairo": "a wide medieval Cairo street with minarets and market awnings",
    "papa": "a great stone hall in the papal palace of Avignon with a throne and two large fires",
    "universidade": "a medieval Paris university hall with an astrolabe and star charts",
    "ceu": "a medieval town rooftop at night under a huge starry sky",
    "praca_alema": "a medieval German town square with half-timbered houses under a grey sky",
    "masmorra": "a bare stone interrogation room with a table, a candle and a heavy door",
    "poco": "a stone well in a small medieval village square near the Alps",
    "estrasburgo": "a medieval Strasbourg square with tall timber houses in winter snow",
    "gibraltar": "a siege camp with tents facing the rock of Gibraltar by the sea, 1350",
    "aldeia": "an abandoned medieval village with overgrown fields and empty houses",
    "lago": "a calm lake and marsh with reeds in the European countryside",
    "colheita": "a golden English wheat field at harvest time with few sheaves, 1349",
    "corte": "a medieval English royal throne room with banners",
    "revolta": "a country road leading to a manor house with smoke on the horizon, 14th century France",
    "londres_r": "the road before medieval London with its walls and river, 1381",
    "ragusa": "the stone walls and harbor of medieval Dubrovnik on the Adriatic, bright summer",
    "lazareto": "a small quarantine island with long low stone buildings in the Venetian lagoon",
    "santos": "the port of Santos in Brazil in 1899 with steamships, warehouses and coffee sacks",
    "rio": "a street in old Rio de Janeiro around 1904 with colonial houses and gas lamps",
    "guiche": "a public health office counter in Rio de Janeiro, early 1900s",
    "quintal": "a cluttered backyard with wooden cages in old Rio de Janeiro, early 1900s",
    "hoje": "a cozy modern room at night with a desk, a lamp and a window",
}

SHIP = "a lone medieval merchant galley with full sail on the misty horizon at dawn, seen from an empty stone pier"
STONE = "a weathered carved gravestone with a cross and ancient script, standing by a mountain lake at golden hour"

ASIA = [58, 25, 100, 55]
MED = "mediterraneo"

# ------------------------------------------------------------------ roteiro visual (um bloco por capítulo)
B = []

# 1 Os culpados errados (abertura de trailer)
B.append([
    ("Imagina isto: uma cidade", M("europa", cam=[4, 45, 13, 52], cid=[cid("Estrasburgo", True, 0.3)], part="brasas", imp=True)),
    ("dois mil vizinhos", C("estrasburgo", [P("nobre", .2, "aponta@.1", "bravo@0"), P("campones", .6, "assusta@.2"), P("dama_1900", .82, "entra<direita@0-.4", "triste@.4", escala=.9)], "≈ 2.000 mortos", "Número de uma crônica", True, "neve", mov="pan_direita")),
    ("por causa da Peste Negra.", C("rua", [P("campones", .3, "entra<esquerda@0-.4", "assusta@.5"), P("monge", .7, "anda=0.55@0-.6", "surpreso@.3")], part="poeira", mov="zoom_in")),
    ("ainda nem tinha chegado lá.", M("europa", rotas=[rota("Messina", "Gênova", "Marselha", (6.5, 46), carga=None, dur=.8)], cid=[cid("Estrasburgo", True, 0.1), cid("Messina", em=0)], part="brasas")),
    ("de uma crônica.", C("frade", [P("monge", .5, "segura@.1", "olha@.5", prop="pena")], part="poeira", mov="pan_esquerda", luz=[(.3, .55, .15)])),
    ("de espalhar a doença.", C("cidade", [P("campones", .2, "aponta@.1", "bravo@0", prop="tocha"), P("nobre", .45, "aponta@.3", "bravo@0"), P("mercador", .8, "assusta@.2", "nega@.6")], part="brasas")),
    ("do mesmo jeito.", M("europa", cid=[cid("Estrasburgo", True, 0)], areas=[area([[2, 45], [12, 45], [13, 51], [4, 52]], "vermelho", em=.2)], cam=[2, 43, 14, 53], part="brasas")),
    ("os ratos.", C("cais_noite", [P("campones", .18, "aponta@.1"), P("cientista", .5, "aponta@.4", "surpreso@.4"), P("nobre", .82, "aponta@.65", "bravo@.6")], part="brasas", mov="pan_direita")),
    ("quem trouxe a morte?", C("cidade", [P("narrador", .5, "entra<esquerda@0-.3", "pensa@.4", fala=True)], part="poeira")),
    ("numa pedra, no meio da Ásia,", M("rota_seda", cam=ASIA, cid=[cid("Issyk-Kul", True, .4)], part="poeira")),
    ("a fome da Itália.", M("mediterraneo", paises=[pais("Itália", "ouro", "Itália", .2)], rot=[rt("trigo", 30, 44, em=.5)], rotas=[rota("Caffa", "Constantinopla", "Messina", "Veneza")])),
    ("se inscreve e deixa o like:", C("atelie", [P("narrador", .5, "aponta@.2", "feliz@0", "acena@.6", fala=True)])),
    (None, C("atelie", [P("narrador", .3, "acena@.1", "feliz@0", fala=True), P("cientista", .72, "entra<direita@0-.4", "concorda@.5", prop="livro")], mov="pan_esquerda")),
])

# 2 Doze navios
B.append([
    ("e quarenta e sete.", M("italia", "Messina, Sicília", "Outubro de 1347", cid=[cid("Messina", True, .3)], cam=[13, 36.5, 18, 40])),
    ("Michele da Piazza.", C("cais", [P("monge", .3, "anda=0.4@0-.4", "aponta@.3", prop="pergaminho"), P("operario", .75, "surpreso@.2")], "Michele da Piazza", "Frade e cronista", True)),
    ("conforme a fonte.", M("italia", cid=[cid("Messina", True, 0), cid("Gênova", em=.1)], rotas=[rota("Gênova", (9.5, 42), (13, 39.5), "Messina")])),
    ("sabia explicar.", C("cais", [P("mercador", .25, "entra<esquerda@0-.3", "triste@.3"), P("campones", .55, "assusta@.3"), P("monge", .82, "pensa@.5")], part="poeira", mov="pan_direita")),
    ("Só que já era tarde.", C("cais", [P("nobre", .3, "aponta@.1-.6", "bravo@0", fala=True), P("mercador", .72, "sai>direita@.4-.9", "triste@.2")])),
    ("os navios trouxeram a peste, fim.", C("cais_noite", [P("campones", .3, "entra<esquerda@0-.3", "assusta@.3"), P("narrador", .75, "cruza_bracos@.5", fala=True)])),
    ("por algum motivo.", C("atelie", [P("narrador", .35, "nega@.1", "pensa@.6", fala=True), P("mercador", .75, "segura@.3", prop="saco_moedas")])),
    ("uma coisa diferente.", I(SHIP, "medieval galley at sea painting", neb=True, mov="zoom_in")),
    ("do lado de fora, esperando.", M(MED, rotas=[rota("Caffa", "Constantinopla", "Messina", dur=.5), rota("Veneza", "Ragusa", em=.55)], cid=[cid("Messina", em=.2), cid("Ragusa", True, .7)])),
    (None, C("atelie", [P("narrador", .25, "aponta@.2", fala=True), P("cientista", .7, "entra<direita@.35-.6", "surpreso@.7")])),
])

# 3 O médico que chegou atrasado
B.append([
    ("máscara com bico de pássaro.", A("Doktor Schnabel von Rom engraving 1656 plague doctor", "poeira", "O médico de bico", "Roma · gravura de 1656", False)),
    ("o mascote oficial.", C("atelie", [P("estudante", .28, "aponta@.3", "surpreso@.3"), P("narrador", .72, "ri@.5", fala=True)])),
    ("Charles de Lorme,", C("atelie", [P("cientista", .5, "entra<direita@0-.3", "segura@.5", prop="livro")], "Charles de Lorme", "Século XVII", True)),
    ("E é uma sátira.", A("Paul Fuerst Der Doctor Schnabel von Rom 1656 satire", "poeira", "1656", "Uma sátira", mov="zoom_out")),
    ("de patinete elétrico.", I("a Renaissance Portuguese explorer stepping off a wooden caravel riding a modern electric scooter onto a tropical beach, comic scene", "caravel arrival painting", "folhas")),
    ("veio bem depois.", C("rua", [P("campones", .3, "fala@.1", "triste@0", fala=True), P("monge", .7, "concorda@.4")], "“Grande mortandade”", "Como se dizia na época", True)),
    ("inventada mais tarde.", C("atelie", [P("narrador", .3, "pensa@.1", fala=True), P("cientista", .72, "nega@.4", prop="pergaminho")])),
    ("virando documento.", C("cartorio", [P("nobre", .3, "segura@.3", prop="pergaminho"), P("campones", .72, "aponta@.1", "bravo@0")], luz=[(.2, .5, .14)])),
    ("viu de verdade.", C("masmorra", [P("narrador", .25, "aponta@.3", fala=True), P("nobre", .65, "cruza_bracos@.4"), P("monge", .87, "pensa@.6")])),
    (None, C("quarto", [P("cientista", .4, "entra<esquerda@0-.4", "olha@.5", prop="livro")], luz=[(.75, .55, .15)])),
])

# 4 O tamanho de um ovo
B.append([
    ("com a peste.", C("florenca", [P("nobre", .5, "segura@.3", "triste@.5", prop="livro")], "Florença", "1348", part="folhas")),
    ("e quarenta e oito.", A("Decameron Boccaccio manuscript illumination 14th century", "poeira", "Decameron", "Giovanni Boccaccio", mov="pan_direita")),
    ("na virilha ou na axila.", C("quarto", [P("monge", .3, "anda=0.4@0-.4", "assusta@.6"), P("campones", .7, "triste@.2", "senta@0")], luz=[(.15, .5, .14)])),
    ("manchas escuras pelo corpo.", C("rua", [P("campones", .3, "surpreso@.2", "assusta@.4"), P("dama_1900", .7, "triste@.5")], part="poeira", mov="pan_esquerda")),
    ("a Yersinia pestis.", A("Yersinia pestis bacteria micrograph", "poeira", "Yersinia pestis", "A bactéria", False)),
    ("de três formas.", C("lab", [P("cientista", .5, "entra<esquerda@0-.3", "aponta@.4", fala=True)])),
    ("pela tosse.", C("lab", [P("cientista", .2, "aponta@.05-.5", fala=True), P("campones", .55, "triste@.2", "assusta@.45"), P("operario", .82, "surpreso@.75")], "Bubônica · Septicêmica · Pneumônica", None, True, mov="pan_direita")),
    ("dependendo da forma.", C("lab", [P("cientista", .35, "segura@.1", prop="pergaminho", fala=True), P("estudante", .72, "surpreso@.5")], "30% a 100%", "Sem tratamento · OMS", True)),
    ("nem antibiótico.", C("quarto", [P("monge", .3, "pensa@.2", "triste@.5"), P("campones", .72, "nega@.4")], luz=[(.5, .45, .15)])),
    ("depois a rua.", C("rua", [P("campones", .18, "triste@0"), P("operario", .45, "triste@.35", "entra<direita@.2-.45"), P("mercador", .78, "assusta@.65")], part="poeira", mov="pan_direita")),
    ("de onde vinha.", C("rua", [P("monge", .35, "olha@.3", "nega@.6"), P("dama_1900", .72, "assusta@.2")], neb=True)),
    ("por muito tempo.", C("cidade", [P("nobre", .2, "bravo@.3", "aponta@.5"), P("campones", .5, "assusta@.1", "bravo@.6"), P("mercador", .8, "nega@.7")], part="brasas")),
    (None, M(MED, rotas=[rota("Messina", "Constantinopla", "Caffa", carga=None, dur=.7)], cid=[cid("Messina", True, 0)])),
])

# 5 O caminho ao contrário
B.append([
    ("já tá em outro lugar.", M(MED, "O caminho ao contrário", "Meses antes · 1347", cid=[cid("Messina", em=0)], rotas=[rota("Messina", (22, 36), "Constantinopla", carga=None)])),
    ("aparece em Constantinopla.", M(MED, cid=[cid("Messina"), cid("Constantinopla", True, .5)], cam=[20, 34, 38, 46])),
    ("em Alexandria, no Egito.", M(MED, cid=[cid("Messina", em=0), cid("Constantinopla", em=0), cid("Alexandria", True, .4)])),
    ("ligados uns aos outros.", M(MED, cid=[cid("Messina", True, 0), cid("Constantinopla", True, 0), cid("Alexandria", True, 0, "esquerda")], rotas=[rota("Constantinopla", "Messina"), rota("Alexandria", "Messina", em=.3), rota("Constantinopla", "Alexandria", em=.5)])),
    ("pulou de cais em cais.", C("cais", [P("operario", .25, "anda=0.45@0-.5"), P("mercador", .75, "aponta@.4", "surpreso@.3")], mov="pan_direita")),
    ("na Crimeia.", M(MAR_NEGRO, cid=[cid("Constantinopla", em=0), cid("Caffa", True, .5)], rot=[rt("Mar Negro", 34, 43, "mar", .1)])),
    ("direto pra Itália.", M(MED, cid=[cid("Caffa", True, 0), cid("Gênova")], rotas=[rota("Caffa", "Constantinopla", "Messina", "Gênova", dur=.8)])),
    ("cabe num trailer.", C("cais_noite", [P("mercador", .25, "entra<direita@0-.3", "assusta@.3"), P("cavaleiro", .65, "bravo@.4", prop="espada"), P("narrador", .87, "ri@.7")], part="brasas")),
    ("por várias rotas.", M(MED, cid=[cid("Caffa", True, 0)], rotas=[rota("Caffa", "Constantinopla", "Messina"), rota("Constantinopla", "Alexandria", em=.3), rota("Caffa", "Constantinopla", (24, 37), "Veneza", em=.5)], rot=[rt("mais de um ano", 24, 33, em=.6)])),
    ("é o começo.", C("caffa", [P("narrador", .25, "aponta@.2", fala=True), P("soldado_napoleao", .75, "entra<direita@.3-.7", "cruza_bracos@.75")], part="poeira")),
    (None, I(STONE, "Nestorian gravestone Semirechye", "poeira", mov="zoom_in", neb=True)),
])

# 6 O ano do Tigre
B.append([
    ("e trinta e oito.", M("rota_seda", "Lago Issyk-Kul", "Quirguistão · 1338", cam=[68, 37, 84, 47], cid=[cid("Issyk-Kul", True, .4)])),
    ("é rota de caravana.", C("montanha", [P("mercador", .2, "entra<esquerda@0-.5", pele="morena"), P("mercador", .5, "anda=0.62@.1-.8", pele="media"), P("campones", .85, "acena@.5", pele="morena")], part="poeira", mov="pan_direita")),
    ("um cemitério cristão.", C("cemiterio", [P("monge", .35, "anda=0.45@0-.5", "olha@.6", pele="media")], neb=True)),
    ("do Oriente Médio.", M("rota_seda", cid=[cid("Issyk-Kul", True, 0)], rot=[rt("língua siríaca", 40, 36, em=.4)], rotas=[rota((40, 36), (58, 37), "Issyk-Kul", carga="caravana")])),
    ("chama ele de fiel.", C("cemiterio", [P("monge", .3, "segura@.3", pele="media", prop="livro"), P("mercador", .7, "triste@.2", pele="morena")], "Sanmaq", "Lápide de 1338", True, mov="pan_esquerda")),
    ("de doze bichos.", I("an ancient Central Asian stone calendar wheel with twelve carved animals, a tiger highlighted in gold, mountain background", "Chinese zodiac animals stone carving", "poeira", "Ano do Tigre", "Ciclo de 12 animais")),
    ("palavras em turco no meio.", C("cemiterio", [P("cientista", .4, "aponta@.3", "surpreso@.5"), P("estudante", .72, "entra<direita@0-.4", "concorda@.6")])),
    ("cada um na sua aldeia.", C("aldeia", [P("campones", .2, "cruza_bracos@.3"), P("campones", .55, "olha@.5"), P("campones", .82, "senta@.1")], mov="pan_direita", part="folhas")),
    ("por um tigre.", C("cemiterio", [P("narrador", .25, "aponta@.2", fala=True), P("monge", .7, "acena@.6", pele="media")])),
    ("já era conectado.", M("mundo", rotas=[rota((12, 42), "Constantinopla", (51, 36), "Issyk-Kul", (108, 34), carga="caravana", dur=.8)], cid=[cid("Issyk-Kul", True, .3)])),
    ("Não era só ele.", C("cemiterio", [P("monge", .4, "triste@.1", "pensa@.5", pele="media")], "Pestilência", "A causa na pedra", True, neb=True, mov="zoom_out")),
    ("repetem a mesma palavra.", C("cemiterio", [P("campones", .2, "triste@0", pele="morena"), P("mercador", .5, "entra<esquerda@.2-.5", "triste@.5", pele="media"), P("monge", .8, "pensa@.6")], "1338–1339", "Os túmulos disparam", True, part="neve")),
    ("podia ser qualquer doença.", C("atelie", [P("cientista", .35, "pensa@.2", fala=True), P("narrador", .72, "nega@.6")])),
    ("poderia imaginar.", M("rota_seda", cid=[cid("Issyk-Kul", True, 0), cid("Constantinopla")], rot=[rt("Messina ← ?", 30, 33, em=.4)], rotas=[rota("Issyk-Kul", (55, 45), "Caffa", carga=None, em=.3)])),
    (None, C("lab", [P("cientista", .45, "entra<direita@0-.4", "segura@.5", prop="livro")], mov="zoom_in")),
])

# 7 O endereço da bactéria
B.append([
    ("desse interrogatório.", C("lab", [P("cientista", .3, "aponta@.4", fala=True), P("cientista", .72, "entra<direita@0-.3", "comemora@.7", cabelo="loiro")], "Revista Nature", "2022", False)),
    ("naqueles cemitérios.", C("cemiterio", [P("cientista", .35, "anda=0.45@0-.5", "olha@.6"), P("estudante", .72, "segura@.4", prop="livro")])),
    ("com sinal da bactéria em três.", C("lab", [P("cientista", .25, "pensa@.2"), P("narrador", .7, "surpreso@.6", fala=True)], "7 pessoas · 3 positivos", "Segundo a imprensa", True)),
    ("o achado é forte.", C("lab", [P("cientista", .5, "concorda@.5", "aponta@.7", fala=True)], mov="pan_esquerda")),
    ("Era a Yersinia pestis.", A("Yersinia pestis scanning electron microscope", "poeira", "Yersinia pestis", "Nos dentes dos mortos", False, "zoom_out")),
    ("a da Peste Negra.", C("lab", [P("cientista", .3, "aponta@.2", fala=True), P("cientista", .72, "surpreso@.4", cabelo="ruivo")], part="poeira", imp=True)),
    ("o nariz da família inteira.", I("an old family photo album on a desk, a great grandmother portrait and many descendants all sharing the same big funny nose, cartoon", "old family photo album", "poeira")),
    ("começado na China perdeu força.", M("asia", paises=[pais("China", "cinza", "hipótese antiga", .2)], cid=[cid("Issyk-Kul", True, .5)])),
    ("daquelas montanhas.", M("asia", cid=[cid("Issyk-Kul", True, 0)], cam=[68, 37, 84, 47], areas=[area([[70, 40], [80, 40], [81, 44], [72, 45]], "ouro", "origem provável", .3)])),
    ("Quem trouxe a morte?", C("atelie", [P("narrador", .5, "anda=0.55@0-.5", "pensa@.3", fala=True)], "Primeira resposta", None, True)),
    ("chegarem a Messina.", M("rota_seda", cid=[cid("Issyk-Kul", True, 0), cid("Constantinopla", em=.2)], rot=[rt("uma bactéria", 72, 47, em=.3)])),
    ("quase dez anos.", M("rota_seda", cid=[cid("Issyk-Kul", True, 0), cid("Messina", True, .2)], rot=[rt("milhares de km · quase 10 anos", 46, 32, em=.5)])),
    ("Não mostra a estrada.", C("montanha", [P("cientista", .35, "olha@.4", "nega@.7"), P("mercador", .72, "sai>direita@.3-.9", pele="morena")], neb=True)),
    (None, C("caffa", [P("cavaleiro", .2, "entra<esquerda@0-.5", prop="lanca"), P("cavaleiro", .5, "entra<esquerda@.2-.7", prop="bandeira"), P("narrador", .82, "aponta@.6", fala=True)], part="poeira", mov="pan_direita")),
])

# 8 A cidade cercada
B.append([
    ("e quarenta.", M(MAR_NEGRO, "Caffa, Crimeia", "Década de 1340", cid=[cid("Caffa", True, .2)], rot=[rt("hoje Feodosia", 35.4, 43.9, em=.5), rt("Mar Negro", 33, 42.6, "mar", .1)])),
    ("só que com muralha.", C("caffa", [P("mercador", .2, "entra<esquerda@0-.4", prop="saco_moedas"), P("mercador", .52, "acena@.4", cabelo="castanho"), P("operario", .82, "anda=0.7@.2-.8")], mov="pan_direita")),
    ("comandada por um cã chamado Janibeg.", M(MAR_NEGRO, areas=[area(HORDA, "vermelho", "Horda de Ouro", .15)], cid=[cid("Caffa", True, 0), cid("Gênova")])),
    ("na casa dos outros.", C("mercado", [P("mercador", .3, "segura@.2", prop="saco_moedas", fala=True), P("samurai", .72, "cruza_bracos@.4", barba=True)], "Janibeg", "Cã da Horda de Ouro", True)),
    ("até a primeira briga.", C("mercado", [P("mercador", .3, "bravo@.3", "aponta@.4"), P("rei", .7, "bravo@.5", "nega@.6", pele="morena")])),
    ("numa cidade vizinha, Tana.", M(MAR_NEGRO, cid=[cid("Caffa"), cid("Tana", True, .4)])),
    ("atrás com um exército.", M(MAR_NEGRO, cid=[cid("Caffa", True, 0), cid("Tana")], rotas=[rota("Tana", (37.5, 45.5), "Caffa", carga=None), rota("Tana", (38, 46), (36, 45.4), carga="caravana", em=.45)])),
    ("Não resolveu.", C("acampamento", [P("cavaleiro", .2, "aponta@.1", prop="espada"), P("cavaleiro", .5, "bravo@.3", prop="lanca"), P("rei", .8, "nega@.6", "triste@.6", pele="morena")], part="poeira")),
    ("que a coisa muda.", C("acampamento", [P("rei", .3, "entra<esquerda@0-.3", "aponta@.4", pele="morena"), P("cavaleiro", .72, "concorda@.6", prop="bandeira")], "Segundo cerco", "1345–1346", True, part="brasas")),
    ("de quem cercava.", C("acampamento", [P("cavaleiro", .25, "triste@.2", "senta@.5"), P("campones", .55, "assusta@.5"), P("rei", .82, "surpreso@.7", pele="morena")], neb=True, mov="pan_esquerda")),
    ("atirar uma flecha.", C("acampamento", [P("cavaleiro", .3, "sai>esquerda@.4-.95", "triste@0"), P("cavaleiro", .65, "senta@.3", "triste@0")], neb=True, mov="zoom_out")),
    ("deve ter parecido milagre.", C("caffa", [P("mercador", .25, "comemora@.3"), P("monge", .55, "surpreso@.1", "feliz@.5"), P("dama_1900", .82, "comemora@.6")])),
    ("A das catapultas.", I("a giant wooden medieval trebuchet swinging its arm toward high city walls at dusk, smoke and dust flying", "medieval trebuchet siege miniature", "brasas", mov="pan_direita")),
    (None, C("caffa", [P("narrador", .3, "aponta@.3", fala=True), P("cavaleiro", .72, "surpreso@.6")], mov="pan_esquerda")),
])

# 9 O homem que não viu
B.append([
    ("no norte da Itália.", C("cartorio", [P("nobre", .5, "segura@.2", "fala@.5", prop="pena", fala=True)], "Gabriele de' Mussi", "Notário · Piacenza", False, luz=[(.2, .5, .14)])),
    ("contaminar a cidade.", C("acampamento", [P("cavaleiro", .2, "anda=0.35@0-.4"), P("rei", .55, "aponta@.3-.8", pele="morena"), P("cavaleiro", .85, "segura@.5", prop="bandeira")], part="brasas", mov="pan_direita")),
    ("guerra biológica da história.", A("medieval siege trebuchet manuscript miniature 14th century", "poeira", "A cena das catapultas", "Iluminura medieval")),
    ("onde ele estava?", C("cartorio", [P("narrador", .28, "aponta@.3", fala=True), P("nobre", .72, "surpreso@.6", prop="pena")])),
    ("No interior da Itália.", M(MED, cid=[cid("Piacenza", True, .2), cid("Caffa")])),
    ("enorme dali.", M(MED, cid=[cid("Piacenza", True, 0, "esquerda"), cid("Caffa", True, 0)], rotas=[rota("Piacenza", (22, 46), "Caffa", carga=None, dur=.7)])),
    ("fonte independente confirma.", C("cartorio", [P("nobre", .3, "pensa@.2", prop="pergaminho"), P("cientista", .72, "nega@.5")])),
    ('um conhecido de um conhecido contou".', C("mercado", [P("mercador", .2, "fala@.05", fala=True), P("campones", .5, "surpreso@.4", "aponta@.6"), P("nobre", .82, "assusta@.75")], "Relato de segunda mão", None, True, mov="pan_direita")),
    ("Também não dá pra cravar.", C("atelie", [P("narrador", .5, "nega@.3", "pensa@.7", fala=True)])),
    ("considera a cena plausível.", C("atelie", [P("cientista", .35, "segura@.1", "concorda@.6", prop="livro", fala=True), P("estudante", .75, "olha@.3", "pensa@.6")], "Mark Wheelis", "Pesquisador", True)),
    ("não decidiu nada.", C("caffa", [P("cientista", .3, "nega@.5", fala=True), P("cavaleiro", .72, "triste@.6")])),
    ("durante mais de um ano.", M(MED, cid=[cid("Caffa", True, 0), cid("Gênova"), cid("Veneza"), cid("Messina")], rotas=[rota("Caffa", "Constantinopla", "Messina"), rota("Messina", "Gênova", em=.3), rota("Constantinopla", (20, 37), "Veneza", em=.45)])),
    ("pode ser culpado de muita coisa.", C("acampamento", [P("rei", .5, "cruza_bracos@.2", "nega@.6", pele="morena")], "Janibeg", None, True)),
    ("que mandou a peste pra Europa.", C("caffa", [P("rei", .3, "sai>esquerda@.5-.95", pele="morena"), P("narrador", .72, "aponta@.2", fala=True)], mov="pan_esquerda")),
    (None, C("cais_noite", [P("mercador", .3, "olha@.3", "pensa@.5"), P("operario", .75, "aponta@.6", "surpreso@.6")], neb=True)),
])

# 10 Os navios que não podiam sair
B.append([
    ("É um embargo.", C("mercado", [P("mercador", .3, "nega@.4", "bravo@.5"), P("rei", .72, "cruza_bracos@.5", pele="morena")], "Embargo", "Mar Negro · 1346", False)),
    ("o comércio entre si.", M(MAR_NEGRO, areas=[area(HORDA, "vermelho", "Horda de Ouro", 0)], paises=[pais("Itália", "ouro", None, .2)], cid=[cid("Caffa", True, .1), cid("Tana")])),
    ("do mundo: trigo.", C("mercado", [P("campones", .3, "entra<esquerda@0-.4", "segura@.5", prop="saco_moedas"), P("mercador", .72, "aponta@.7")], part="poeira", mov="pan_direita")),
    ("chamou atenção pra isso.", C("atelie", [P("cientista", .45, "entra<esquerda@0-.3", "aponta@.5", fala=True, cabelo="loiro")], "Hannah Barker", "Historiadora", True)),
    ("ficou parada com eles.", C("cais", [P("mercador", .25, "cruza_bracos@.3", "triste@.3"), P("operario", .65, "senta@.4"), P("campones", .87, "nega@.6")], neb=True)),
    ("E não atravessava.", M(MAR_NEGRO, cid=[cid("Caffa", True, 0), cid("Constantinopla")], areas=[area([[31, 45], [40, 44], [41, 47], [33, 47]], "vermelho", "peste", .2)])),
    ("Ninguém percebeu.", C("cidade", [P("campones", .25, "feliz@.1", "anda=0.4@0-.6"), P("dama_1900", .6, "acena@.3"), P("mercador", .85, "olha@.6")], part="folhas", mov="pan_esquerda")),
    ("Os navios voltam a carregar.", C("cais", [P("operario", .2, "entra<esquerda@0-.3", "segura@.4", prop="saco_moedas"), P("mercador", .52, "aponta@.3", "feliz@0"), P("rei", .83, "concorda@.5", pele="morena")], "Fim do embargo", "Abril de 1347", True)),
    ("Era a paz.", C("conselho", [P("mercador", .3, "comemora@.4"), P("rei", .72, "feliz@.2", "concorda@.5", pele="morena")])),
    ("do outro lado de dois mares?", M(MED, cid=[cid("Veneza", True, 0), cid("Tana", True, .3)], rotas=[rota("Veneza", (19, 39), (26, 37), "Constantinopla", "Caffa", "Tana", dur=.7)])),
    ("e cinco.", C("atelie", [P("narrador", .3, "aponta@.3", fala=True), P("cientista", .72, "entra<direita@0-.3", "segura@.6", prop="pergaminho")], "Dezembro de 2025", "Uma hipótese nova", True)),
    (None, I("a huge volcano erupting violently on a remote island at night, a towering ash column and glowing embers", "volcano eruption painting", "brasas", mov="pan_direita")),
])

# 11 O vulcão sem nome
B.append([
    ("Um vulcão entra em erupção.", I("an unknown volcano exploding, a colossal ash cloud spreading across the whole sky, lava and lightning", "volcanic eruption 19th century painting", "brasas", "Lugar desconhecido", "Por volta de 1345", False, imp=True)),
    ("Também não.", M("mundo", rot=[rt("?", -90, 15, em=.15), rt("?", 110, -5, em=.4), rt("?", -20, 62, em=.65)])),
    ("onde ela é frágil.", C("atelie", [P("cientista", .3, "segura@.1", prop="pergaminho", fala=True), P("cientista", .72, "concorda@.6", cabelo="castanho")], "Hipótese", "Martin Bauch e Ulf Büntgen", False, mov="pan_direita")),
    ("e o clima esfria.", I("a hazy volcanic veil high in the sky dimming a pale sun over a cold medieval landscape", "dim sun winter landscape painting", "poeira", neb=True)),
    ("e cinco a quarenta e sete.", M("europa", areas=[area([[-6, 37], [3, 44], [15, 46], [28, 45], [26, 38], [15, 37], [0, 36]], "azul", "verões frios e úmidos", .2)], cid=[cid("Veneza"), cid("Gênova")])),
    ("sono de governante.", C("campo_chuva", [P("campones", .25, "triste@.1", "nega@.4"), P("campones", .55, "assusta@.3"), P("nobre", .83, "pensa@.7")], "Colheita ruim, pão caro", None, True, "chuva")),
    ("e tinham navio.", M("italia", cid=[cid("Veneza", True, .1), cid("Gênova", True, .3), cid("Pisa", True, .5)])),
    ("foram buscar longe.", C("conselho", [P("senador", .2, "aponta@.4", fala=True), P("mercador", .52, "segura@.3", prop="saco_moedas"), P("nobre", .83, "concorda@.6")], mov="pan_esquerda")),
    ("colada no mar Negro.", M(MED, cid=[cid("Veneza"), cid("Gênova"), cid("Tana", True, .4)], rotas=[rota("Veneza", (19, 39), "Constantinopla", "Tana", dur=.7)], rot=[rt("Mar de Azov", 37, 46.3, "mar", .5)])),
    ("tinha acabado de cair.", C("mercado", [P("mercador", .3, "comemora@.5"), P("campones", .72, "segura@.2", prop="saco_moedas", pele="media")], part="poeira")),
    ("já tinha peste.", C("cais_noite", [P("mercador", .4, "assusta@.5", "olha@.2"), P("operario", .72, "anda=0.62@0-.5")], neb=True)),
    (None, C("universidade", [P("cientista", .3, "aponta@.3"), P("monge", .72, "entra<direita@0-.4", "concorda@.6")], "1345", "Guarde este ano", True)),
])

# 12 O navio do pão
B.append([
    ("e quarenta e sete.", M("italia", "Veneza", "2º semestre de 1347", cid=[cid("Veneza", True, .2)], cam=[10, 43.5, 15, 47])),
    ("olha pra ele com fome.", I(SHIP, "medieval galley at sea painting", "poeira", mov="zoom_out", neb=True)),
    ("Vinha comida.", C("cais", [P("campones", .2, "comemora@.4", "feliz@.2"), P("dama_1900", .52, "acena@.3"), P("senador", .83, "feliz@.5", "aponta@.6")], mov="pan_direita")),
    ("de aguentar a viagem.", C("celeiro", [P("operario", .3, "segura@.3", prop="saco_moedas"), P("cientista", .72, "aponta@.4", "surpreso@.6")], "Hipótese", "Pulgas no grão", True)),
    ("no mesmo porão.", C("celeiro", [P("mercador", .35, "anda=0.45@0-.5", "assusta@.6"), P("operario", .72, "triste@.6")], neb=True, mov="zoom_in")),
    ("navios de grão.", C("doge", [P("senador", .3, "segura@.2", prop="pergaminho"), P("cientista", .72, "aponta@.4", fala=True)], "Menos de 2 meses", "Dos navios aos primeiros casos", True)),
    ("na primeira onda.", M("italia", cid=[cid("Veneza", True, 0), cid("Milão", True, .3, "esquerda")], rot=[rt("sem aquele trigo", 9, 46.3, em=.45)])),
    ("fica menos claro.", M("italia", cid=[cid("Veneza"), cid("Florença", True, .3), cid("Siena", True, .5, "esquerda")], rot=[rt("?", 12.6, 43.3, em=.6)])),
    ("Então é talvez.", C("celeiro", [P("cientista", .3, "nega@.4", fala=True), P("narrador", .72, "pensa@.5")])),
    ("como isso muda a pergunta.", C("atelie", [P("narrador", .5, "anda=0.45@0-.4", "aponta@.6", fala=True)])),
    ("tentando evitar a fome.", C("doge", [P("senador", .35, "entra<esquerda@0-.3", "segura@.4", prop="pergaminho"), P("campones", .72, "triste@.2", "feliz@.7")], mov="pan_esquerda")),
    ("que qualquer catapulta.", C("doge", [P("senador", .3, "pensa@.2"), P("narrador", .72, "concorda@.6", fala=True)])),
    (None, C("esgoto", [P("cientista", .35, "olha@.3", "aponta@.6", prop="tocha"), P("estudante", .72, "entra<direita@0-.4", "assusta@.6")], "O suspeito de quatro patas", None, True, luz=[(.35, .5, .16)])),
])

# 13 O rato pede a palavra
B.append([
    ("a pessoa morre.", C("esgoto", [P("campones", .3, "assusta@.3", "triste@.7"), P("narrador", .72, "aponta@.15-.6", fala=True)], "Rato → pulga → pessoa", "O modelo clássico")),
    ("em surtos modernos.", C("lab", [P("cientista", .4, "aponta@.3", "concorda@.6", fala=True), P("estudante", .75, "pensa@.5")])),
    ("O problema é a velocidade.", I("a cartoon brown rat running very slowly beside a much faster dark shadow racing across a map of medieval Europe", "rat engraving antique", "poeira")),
    ("desses séculos em que a peste ficou indo e voltando.", C("lab", [P("cientista", .25, "segura@.2", prop="livro"), P("cientista", .55, "aponta@.4", cabelo="loiro"), P("estudante", .83, "surpreso@.6")], "9 surtos europeus", "Estudo de 2018", True, mov="pan_direita")),
    ("parasitas do próprio ser humano.", C("lab", [P("cientista", .5, "aponta@.2-.5", "pensa@.6", fala=True)], "Rato · ar · parasitas humanos", "Três cenários", True)),
    ("Piolho de gente.", C("lar", [P("campones", .3, "surpreso@.2", "assusta@.6"), P("dama_1900", .72, "triste@.5")], luz=[(.8, .6, .14)])),
    ("melhor os números.", C("lab", [P("cientista", .35, "comemora@.5"), P("narrador", .72, "surpreso@.4", fala=True)], "7 de 9 surtos", None, True)),
    ("o cobertor passado adiante.", C("lar", [P("dama_1900", .3, "segura@.3"), P("campones", .72, "anda=0.55@.1-.6", "triste@.6")], mov="pan_esquerda", part="poeira")),
    ("não é testemunha ocular.", C("conselho", [P("cientista", .3, "nega@.3", fala=True), P("senador", .72, "cruza_bracos@.5")])),
    ("uma dúvida razoável.", I("a cartoon rat standing in a medieval courtroom behind a wooden stand, a lawyer in a black robe gesturing dramatically", "rat courtroom cartoon", "poeira")),
    ("muda a imagem inteira.", C("atelie", [P("narrador", .5, "pensa@.2", "surpreso@.6", fala=True)])),
    ("bem longe da gente.", C("esgoto", [P("nobre", .35, "assusta@.3", "nega@.6"), P("campones", .75, "aponta@.4")])),
    ("veio dar um abraço.", C("lar", [P("mercador", .3, "entra<esquerda@0-.4", "feliz@.2"), P("dama_1900", .65, "comemora@.4", "surpreso@.8")], luz=[(.85, .6, .14)])),
    (None, M("italia", "Portos da Itália", "Começo de 1348", cid=[cid("Gênova", True, .2), cid("Veneza", True, .35), cid("Messina", em=.1)], rotas=[rota("Messina", (9.5, 42), "Gênova")])),
])

# 14 O porto decide
B.append([
    ("e quarenta e oito.", M("europa", "Gênova, Veneza, Marselha", "Janeiro de 1348", cam=[1, 40, 16, 47], cid=[cid("Gênova", True, .2), cid("Veneza", True, .35), cid("Marselha", True, .5, "esquerda")])),
    ("corre na frente dela.", C("cais", [P("campones", .2, "entra<esquerda@0-.3", "aponta@.4"), P("mercador", .55, "assusta@.5"), P("dama_1900", .83, "surpreso@.7")], mov="pan_direita")),
    ("Tem alguém doente?", C("cais", [P("nobre", .3, "aponta@.2", fala=True), P("monge", .72, "pensa@.4", "nega@.8")], neb=True)),
    ("eu preciso?", C("celeiro", [P("mercador", .35, "olha@.2", "pensa@.4"), P("operario", .75, "segura@.5", prop="saco_moedas")])),
    ("o povo tá com fome.", C("mercado", [P("campones", .18, "triste@.1"), P("senador", .5, "entra<esquerda@0-.3", "pensa@.5"), P("dama_1900", .82, "bravo@.6", "aponta@.7")], "Você governa o porto", None, True, mov="pan_esquerda")),
    ("tinha gente morrendo.", C("cais", [P("operario", .25, "entra<direita@0-.3", "aponta@.4", fala=True), P("senador", .7, "assusta@.6")])),
    ("encara a fome?", C("cais", [P("senador", .5, "olha@.2", "pensa@.4"), P("campones", .2, "comemora@.15-.45", "feliz@0"), P("monge", .82, "nega@.6")], "Atraca ou vai embora?", None, True)),
    ("atraca ou vai embora, e por quê.", C("atelie", [P("narrador", .5, "aponta@.2", "acena@.7", fala=True)])),
    ("em mais gente.", C("atelie", [P("narrador", .3, "feliz@0", "aponta@.3", fala=True), P("estudante", .72, "entra<direita@0-.4", "comemora@.6")])),
    ("quase ninguém pensa.", C("ragusa", [P("narrador", .3, "pensa@.4", fala=True), P("nobre", .75, "cruza_bracos@.6")], mov="pan_direita")),
    ("já estava em terra firme.", M("italia", cid=[cid("Gênova", True, 0), cid("Veneza", True, 0)], areas=[area([[8, 44.5], [13, 46], [13.5, 43.5], [10, 43]], "vermelho", em=.3)], rotas=[rota("Gênova", "Florença", carga="caravana", em=.5)])),
    (None, M("italia", cid=[cid("Florença", True, .4)], cam=[9, 42.5, 13.5, 45])),
])

# 15 A cidade dos banqueiros
B.append([
    ("por dentro.", C("florenca", [P("nobre", .3, "segura@.2", "triste@.3", prop="pena"), P("campones", .72, "sai>direita@.3-.95")], "Florença", "Primavera de 1348")),
    ("qualquer estatística.", C("rua", [P("narrador", .5, "entra<esquerda@0-.3", "aponta@.6", fala=True)])),
    ("jogados na rua.", C("rua", [P("campones", .3, "entra<esquerda@0-.3", "segura@.3", "sai>esquerda@.6-.95")], part="folhas", mov="pan_direita")),
    ("em cima dos trapos.", I("two curious pigs sniffing and tugging at old ragged cloth in a narrow empty medieval street", "medieval pigs manuscript illustration", "poeira", mov="zoom_in")),
    ("a gente não tem como saber.", C("rua", [P("nobre", .3, "aponta@.2", "surpreso@0"), P("narrador", .72, "nega@.6", fala=True)])),
    ("virou perigo.", C("rua", [P("campones", .3, "assusta@.3"), P("dama_1900", .72, "nega@.5", "assusta@.2")], neb=True, mov="pan_esquerda")),
    ("entre março e julho.", C("florenca", [P("nobre", .5, "segura@.2", "fala@.4", prop="livro", fala=True)], "Mais de 100 mil?", "A conta de Boccaccio", True)),
    ("quase ninguém.", C("florenca", [P("cientista", .3, "nega@.2", fala=True), P("estudante", .72, "surpreso@.6")], "≈ 110 a 120 mil", "Moradores dez anos antes", True)),
    ("por volta de cinquenta mil.", C("florenca", [P("campones", .25, "olha@.3"), P("cientista", .7, "segura@.2", prop="pergaminho")], "≈ 50 mil", "Florença em 1351", True, mov="pan_direita")),
    ("pouco mais de uma década.", C("aldeia", [P("dama_1900", .35, "triste@.2"), P("campones", .7, "sai>direita@.3-.95", "triste@0")], part="folhas", mov="zoom_out")),
    ("Não errou o susto.", C("rua", [P("nobre", .4, "assusta@.5", prop="pena"), P("monge", .75, "concorda@.6")])),
    (None, C("lar", [P("mercador", .3, "segura@.3", "triste@.5"), P("dama_1900", .72, "anda=0.62@0-.4", "pensa@.6")], luz=[(.85, .6, .14)])),
])

# 16 As camadas
B.append([
    ("onde enterrar.", C("valas", [P("monge", .4, "anda=0.5@0-.5", "triste@0"), P("campones", .75, "senta@.3", "triste@0")], "Florença", "1348", neb=True)),
    ("e mais terra.", C("valas", [P("operario", .25, "anda=0.35@0-.4", "triste@0"), P("campones", .6, "triste@0", "pensa@.5"), P("monge", .85, "segura@.3", prop="livro")], mov="pan_direita", part="folhas")),
    ("uns trinta anos depois.", C("cartorio", [P("nobre", .5, "segura@.2", prop="pena", cabelo="grisalho", barba=True)], "Marchionne di Coppo Stefani", "Cronista florentino", True, luz=[(.2, .5, .14)])),
    ("de massa e de queijo.", I("a rustic layered lasagna with pasta and cheese on a wooden family table lit by a candle, medieval Italian kitchen", "medieval Italian kitchen painting", "poeira", luz=[(.2, .4, .15)])),
    ("ajudasse o leitor a enxergar.", C("cartorio", [P("nobre", .35, "pensa@.2", prop="pena", cabelo="grisalho", barba=True), P("narrador", .75, "nega@.3", fala=True)], mov="pan_esquerda")),
    ("na cidade dele.", C("lar", [P("nobre", .25, "senta@0", "triste@.5"), P("dama_1900", .55, "feliz@0", "segura@.3"), P("estudante", .82, "ri@.2")], luz=[(.5, .55, .16)])),
    ("o nome falado em voz alta.", C("cidade", [P("monge", .18, "segura@.1", prop="livro"), P("dama_1900", .45, "triste@.3"), P("campones", .65, "entra<direita@.2-.5", "triste@0"), P("mercador", .86, "entra<direita@.35-.7", "triste@0")], neb=True)),
    ("pros rituais.", C("valas", [P("monge", .5, "nega@.3", "triste@0", "sai>direita@.6-.95")], neb=True, mov="zoom_out")),
    ("uma pessoa só.", C("valas", [P("campones", .5, "triste@0", "senta@.4")], part="folhas", mov="zoom_in")),
    (None, M("italia", cid=[cid("Florença", em=0), cid("Siena", True, .4)], cam=[9.5, 42.5, 13, 44.5])),
])

# 17 O pai de Siena
B.append([
    ("e quarenta e oito.", M("italia", "Siena", "Maio de 1348", cid=[cid("Siena", True, .2)], cam=[9.5, 42, 13.5, 44.5])),
    ("em qualquer ano.", C("cartorio", [P("mercador", .5, "segura@.2", "olha@.6", prop="pena")], "Agnolo di Tura", "Cronista de Siena", True, luz=[(.2, .5, .14)])),
    ("aparece a casa dele.", C("lar", [P("mercador", .4, "entra<esquerda@0-.5", "triste@.6")], neb=True)),
    ("com as próprias mãos.", C("valas", [P("mercador", .5, "triste@0")], mov="zoom_in", neb=True)),
    ("O número não muda. Cinco.", I("a single candle burning beside five small empty wooden stools in a quiet dark room", "single candle still life painting", "poeira", mov="zoom_in", luz=[(.5, .45, .18)])),
    ("Ela não precisa de mim.", C("lar", [P("mercador", .5, "senta@0", "triste@0")], mov="zoom_out", luz=[(.8, .6, .12)])),
    ("feito de pedra.", A("Siena Duomo Nuovo facciatone photograph", "poeira", "Siena", "O Duomo Nuovo")),
    ("um pedaço da nova.", C("siena", [P("nobre", .3, "aponta@.3", "feliz@0", fala=True), P("operario", .65, "anda=0.75@0-.6"), P("mercador", .9, "concorda@.6")], "1339", "A catedral gigante", True)),
    ("acreditava no futuro.", C("siena", [P("operario", .2, "segura@.2"), P("operario", .5, "comemora@.4"), P("nobre", .82, "aponta@.6", "feliz@0")], mov="pan_direita", part="folhas")),
    ("na conta da doença.", C("siena", [P("operario", .3, "sai>esquerda@.2-.8", "triste@0"), P("cientista", .72, "pensa@.5", fala=True)])),
    ("a obra foi abandonada.", C("siena", [P("operario", .4, "sai>esquerda@.3-.9", "triste@0"), P("nobre", .72, "triste@.4")], "1357", "A obra para", True, neb=True)),
    ("ao lugar prometido.", I("a huge lonely unfinished marble cathedral wall with an empty doorway opening onto blue sky, Siena", "Siena facciatone cathedral", "folhas", mov="pan_esquerda")),
    (None, C("biblioteca", [P("cavalheiro_1900", .45, "entra<direita@0-.4", "segura@.6", "triste@.5", prop="livro")], luz=[(.25, .55, .15)])),
])

# 18 A anotação no livro
B.append([
    ("guarda uma data.", M("europa", "Milão e Avignon", "6 de abril de 1348", cam=[1, 42, 13, 47], cid=[cid("Milão", True, .2), cid("Avignon", em=.5, lado="esquerda")])),
    ("uma mulher chamada Laura.", M("europa", cid=[cid("Avignon", True, 0, "esquerda"), cid("Milão")], cam=[1, 42, 9, 46])),
    ("muito pouco sobre ela.", I("the silhouette of an unknown medieval woman seen from behind at an arched window at sunset", "medieval lady window painting", "folhas", mov="zoom_in")),
    ("a falar de amor.", C("biblioteca", [P("nobre", .45, "segura@.1", "fala@.4", prop="pena", fala=True)], "Francesco Petrarca", "Poeta", True, luz=[(.25, .55, .15)])),
    ("viajar até ele.", C("biblioteca", [P("mercador", .25, "entra<esquerda@0-.4", "segura@.4", prop="pergaminho"), P("nobre", .65, "surpreso@.5", "triste@.7")])),
    ("ele guardou nesse livro.", C("biblioteca", [P("nobre", .45, "triste@0", "senta@.1", "segura@.5", prop="pena")], mov="pan_direita", luz=[(.7, .5, .14)])),
    ("como quem leva um amigo.", A("Ambrosian Virgil Petrarch Simone Martini frontispiece", "poeira", "O Virgílio de Petrarca", "Obras do poeta romano", False)),
    ("na Biblioteca Ambrosiana.", A("Biblioteca Ambrosiana Milan library interior", "poeira", "Biblioteca Ambrosiana", "Milão", mov="pan_direita")),
    ("por ser tão pequeno.", I("an old leather manuscript open on a wooden desk with a short handwritten note in the margin, a quill and a dried flower", "manuscript marginalia photograph", "poeira", mov="zoom_in", luz=[(.2, .4, .14)])),
    ("Uma anotação num livro, não.", C("biblioteca", [P("narrador", .35, "pensa@.2", fala=True), P("estudante", .72, "segura@.4", prop="livro")])),
    ("dentro de um livro.", C("hoje", [P("estudante", .4, "segura@.2", "feliz@.4", prop="livro"), P("narrador", .75, "concorda@.6")], luz=[(.8, .5, .14)])),
    ("onde morava o papa.", M("europa", cam=[1, 42, 9, 46], cid=[cid("Avignon", True, .2)], paises=[pais("França", "roxo", None, 0)])),
    ("com um médico do lado.", C("papa", [P("rei", .35, "senta@0", "triste@.5", barba=True), P("cientista", .72, "entra<direita@.2-.6", "segura@.7", prop="livro")], part="brasas")),
    ("parece absurdo.", C("papa", [P("cientista", .3, "aponta@.2-.7", fala=True), P("rei", .68, "surpreso@.5")], mov="pan_esquerda")),
    (None, M(MED, cid=[cid("Avignon", True, 0, "esquerda"), cid("Túnis", True, .4), cid("Cairo", em=.6)], rotas=[rota("Marselha", (7, 39), "Túnis", em=.3)])),
])

# 19 Do outro lado do mar
B.append([
    ("pra mesma doença.", C("tunis", [P("estudante", .5, "triste@0", "senta@.5", pele="morena")], "Túnis, norte da África", "1348–1349", neb=True)),
    ("aos vinte anos.", M(MED, paises=[pais("Tunísia", "ouro", None, .2)], cid=[cid("Túnis", True, .4)])),
    ("e por que elas caem.", C("tunis", [P("monge", .4, "entra<esquerda@0-.3", "segura@.4", "pensa@.7", prop="pergaminho", pele="morena", barba=True)], "Ibn Khaldun", "Historiador", True)),
    ("que ela não estivesse lá.", C("tunis", [P("monge", .35, "pensa@.2", pele="morena", barba=True), P("narrador", .72, "concorda@.6", fala=True)], mov="pan_direita")),
    ("um erro de enquadramento.", M("mediterraneo", paises=[pais("Egito,Líbia,Tunísia,Argélia,Marrocos,Síria,Turquia", "verde", None, .3)], rot=[rt("não foi só a Europa", 16, 30, em=.5)])),
    ("em cerca de oito meses.", C("cairo", [P("mercador", .2, "triste@.2", pele="morena"), P("campones", .52, "sai>direita@.3-.95", pele="morena"), P("dama_1900", .82, "triste@.6", pele="morena")], "Cairo", "Perdas de 1/3 a 40%", True, mov="pan_esquerda")),
    ("de ninguém.", M(MED, cid=[cid("Constantinopla", True, .05), cid("Alexandria", True, .2), cid("Túnis", True, .35), cid("Cairo", em=.5)])),
    ("todo mundo enterrou gente.", C("cidade", [P("monge", .2, "triste@0", prop="livro"), P("mercador", .52, "triste@.3", pele="morena", barba=True), P("campones", .82, "triste@.5")], "Cristãos, muçulmanos, judeus", None, True, neb=True)),
    ("que não sabe disso.", C("cidade", [P("nobre", .3, "nega@.4", "cruza_bracos@.6"), P("senador", .72, "sai>direita@.4-.9")])),
    ("a conclusão óbvia.", C("atelie", [P("narrador", .5, "pensa@.2", "aponta@.6", fala=True)])),
    ("Olharam pra cima.", C("ceu", [P("cientista", .3, "aponta@.3", "surpreso@.6"), P("monge", .7, "olha@.2", "aponta@.65")], part="poeira", mov="sobe")),
    (None, C("papa", [P("cientista", .4, "entra<esquerda@0-.3", "olha@.5", "aponta@.7")], part="brasas")),
])

# 20 O papa entre as fogueiras
B.append([
    ("e quarenta e oito.", M("europa", "Palácio dos Papas, Avignon", "1348", cam=[1, 42, 9, 46], cid=[cid("Avignon", True, .3)])),
    ("ele fica.", C("papa", [P("cientista", .45, "entra<esquerda@0-.5", "cruza_bracos@.7", barba=True)], "Guy de Chauliac", "Médico do papa", True)),
    ("escrevendo sobre a doença.", C("rua", [P("cientista", .3, "segura@.4", prop="pena", barba=True), P("campones", .72, "sai>direita@0-.5", "assusta@0")], mov="pan_direita")),
    ("entre duas grandes fogueiras.", C("papa", [P("cientista", .2, "aponta@.3", barba=True, fala=True), P("rei", .55, "senta@0", "surpreso@.6")], "Clemente VI", "Papa", True, part="brasas", luz=[(.35, .65, .16), (.75, .65, .16)])),
    ("feito frango de padaria.", I("a sweating elderly pope in white robes sitting on a throne between two huge roaring fires, comic expression", "fireplace medieval palace painting", "brasas", mov="zoom_in", luz=[(.2, .6, .18), (.8, .6, .18)])),
    ("e o fogo limparia o ar.", C("papa", [P("cientista", .3, "aponta@.2", "fala@.3", fala=True, barba=True), P("monge", .72, "concorda@.6")], "“Ar corrompido”", "A teoria da época", True, part="brasas")),
    ("Mas o papa sobreviveu.", C("papa", [P("rei", .5, "feliz@.3", "comemora@.4")], part="brasas", mov="zoom_out")),
    ("faz sentido até hoje.", C("papa", [P("rei", .3, "senta@0", "cruza_bracos@.4"), P("narrador", .72, "aponta@.3", "concorda@.7", fala=True)], luz=[(.5, .65, .15)])),
    ("que confunde todo mundo.", C("atelie", [P("cientista", .35, "surpreso@.3"), P("estudante", .72, "pensa@.5")])),
    ("a fogueira mais bonita.", C("papa", [P("rei", .25, "feliz@0"), P("nobre", .55, "comemora@.5"), P("monge", .83, "aponta@.6")], part="brasas", mov="pan_esquerda")),
    ("uma resposta oficial.", C("corte", [P("rei", .4, "aponta@.4", "bravo@.5", fala=True), P("mercador", .75, "assusta@.6")], "Rei da França", None, True)),
    ("assinado e solene.", C("universidade", [P("cientista", .2, "segura@.3", prop="pergaminho"), P("cientista", .52, "entra<direita@0-.4", cabelo="grisalho", barba=True), P("monge", .83, "concorda@.6")])),
    (None, C("ceu", [P("cientista", .45, "aponta@.3", fala=True, barba=True)], part="poeira", mov="sobe")),
])

# 21 Três planetas
B.append([
    ("e quarenta e oito.", M("europa", "Paris", "Outubro de 1348", cam=[-2, 46, 8, 51], cid=[cid("Paris", True, .3)])),
    ("o parecer sobre a peste.", C("corte", [P("cientista", .28, "anda=0.38@0-.4", "segura@.4", prop="pergaminho"), P("rei", .72, "senta@0", "olha@.3")], "Filipe VI", "Rei da França", True)),
    ("na ciência da época.", A("University of Paris medieval manuscript doctors lecture miniature", "poeira", "Faculdade de Medicina de Paris", "Parecer de 1348")),
    ("um encontro de planetas.", C("universidade", [P("cientista", .3, "aponta@.3", fala=True, barba=True), P("rei", .72, "surpreso@.6")])),
    ("adoecia as pessoas.", I("the planets Saturn, Jupiter and Mars huddled together in a huge night sky, sending a sickly green haze down over a sleeping medieval city", "medieval astronomy planets manuscript", "poeira", "Saturno · Júpiter · Marte", "Março de 1345", mov="zoom_in")),
    ("retrógrado com diploma.", C("universidade", [P("cientista", .3, "segura@.1", prop="pergaminho", barba=True), P("narrador", .72, "ri@.4", fala=True)])),
    ("aquele vulcão desconhecido.", C("ceu", [P("narrador", .28, "surpreso@.3", "aponta@.5", fala=True), P("cientista", .72, "concorda@.7")], "1345", "O mesmo ano", True)),
    ("não dá razão pra eles.", C("universidade", [P("cientista", .3, "cruza_bracos@.2", barba=True), P("cientista", .72, "nega@.5", cabelo="loiro")])),
    ("não causa peste.", C("ceu", [P("narrador", .5, "nega@.3", fala=True)], part="poeira")),
    ("no céu daquele ano.", C("lab", [P("cientista", .35, "olha@.3", "aponta@.6"), P("estudante", .72, "segura@.4", prop="livro")], mov="pan_direita")),
    ("nos dois lados.", C("universidade", [P("cientista", .3, "pensa@.2", barba=True), P("cientista", .72, "pensa@.4", cabelo="castanho")])),
    ("machucar um planeta.", I("an angry cartoon medieval crowd with pitchforks uselessly shouting up at a calm smiling planet in the night sky", "medieval sky planet engraving", "poeira", mov="pan_esquerda")),
    ("tinha descido do céu.", C("cidade", [P("campones", .25, "olha@.2", "aponta@.6", "bravo@.5"), P("nobre", .6, "bravo@.6", prop="tocha"), P("mercador", .85, "assusta@.7")], part="brasas")),
    (None, M("europa", paises=[pais("Alemanha", "vermelho", None, .2)], rot=[rt("sobre os vizinhos", 12, 54, em=.3), rt("sobre as próprias costas", 4, 47, em=.65)])),
])

# 22 Os homens do chicote
B.append([
    ("chegando na sua cidade em procissão.", C("praca_alema", [P("monge", .18, "entra<esquerda@0-.5"), P("monge", .42, "entra<esquerda@.15-.65"), P("monge", .66, "entra<esquerda@.3-.8")], "Terras alemãs", "1349", part="poeira", mov="pan_direita")),
    ("cidade seguinte.", A("flagellants 1349 Nuremberg Chronicle woodcut", "poeira", "A procissão", "Gravura antiga")),
    ("e quarenta e nove.", M("europa", paises=[pais("Alemanha", "roxo", None, 0)], rotas=[rota((13.4, 52.5), (10, 50), "Estrasburgo", "Tournai", carga="caravana", dur=.8)], rot=[rt("flagelantes", 11, 54, em=.2)])),
    ("alguém precisa pagar.", C("praca_alema", [P("monge", .35, "aponta@.3", "fala@.1", fala=True, barba=True), P("campones", .72, "assusta@.6")])),
    ("ele perdoe todo mundo.", C("praca_alema", [P("monge", .2, "comemora@.3", "triste@0"), P("monge", .5, "triste@0", "senta@.4"), P("dama_1900", .82, "pensa@.6")], neb=True)),
    ("tentando negociar.", C("praca_alema", [P("monge", .3, "comemora@.2", "triste@0"), P("narrador", .72, "concorda@.5", fala=True)], mov="pan_esquerda")),
    ("O que sobra pra oferecer?", C("quarto", [P("campones", .35, "triste@0", "senta@.3"), P("dama_1900", .7, "triste@.2", "pensa@.7")], luz=[(.15, .5, .14)])),
    ("e ele é cruel.", C("praca_alema", [P("narrador", .5, "aponta@.3", "nega@.7", fala=True)])),
    ("o que a situação pedia.", M("europa", cam=[2, 46, 16, 54], rotas=[rota((13.4, 52.5), (10, 50), "Estrasburgo", carga="caravana"), rota("Estrasburgo", "Tournai", carga="caravana", em=.4)], areas=[area([[3, 48], [12, 47], [14, 53], [4, 53]], "vermelho", em=.6)], rot=[rt("multidão na praça", 9, 52, em=.5)])),
    ("sem padre mandando.", C("conselho", [P("monge", .3, "cruza_bracos@.4"), P("rei", .72, "bravo@.5", "nega@.6", barba=True)])),
    ("condenou o movimento.", C("papa", [P("rei", .4, "aponta@.3", "bravo@.2", fala=True), P("monge", .75, "assusta@.6")], "20 de outubro de 1349", "Clemente VI condena", True)),
    ("que muita gente ignorou.", C("papa", [P("rei", .35, "segura@.3", prop="pergaminho"), P("narrador", .75, "pensa@.5", fala=True)], mov="pan_direita")),
    (None, C("cidade", [P("monge", .2, "sai>esquerda@.2-.7"), P("campones", .55, "aponta@.4", "bravo@.3", prop="tocha"), P("nobre", .82, "bravo@.6")], part="brasas")),
])

# 23 A confissão de Agimet
B.append([
    ("e quarenta e oito.", M("europa", "Châtel, perto de Genebra", "Outubro de 1348", cam=[4, 44.5, 10, 48], cid=[cid("Genebra", em=.2, lado="esquerda"), cid("Châtel", True, .4)])),
    ("é interrogado.", C("masmorra", [P("campones", .65, "senta@0", "assusta@.3", barba=True), P("nobre", .3, "entra<esquerda@0-.4", "cruza_bracos@.5")], "Agimet", "Judeu, interrogado em 1348", True, luz=[(.5, .5, .14)])),
    ("pra espalhar a peste.", C("poco", [P("nobre", .3, "aponta@.3", "bravo@0"), P("campones", .72, "assusta@.5", "nega@.7", barba=True)], mov="pan_direita")),
    ("que ninguém conhecia.", I("a quiet clear stone well in an alpine village, calm water reflecting the sky, nothing strange inside", "medieval village well painting", "folhas", "Não havia veneno", None)),
    ("os interrogadores queriam ouvir.", C("masmorra", [P("nobre", .28, "bravo@0", "aponta@.3", fala=True), P("campones", .7, "senta@0", "triste@.2", barba=True)], neb=True)),
    ("com veneno.", C("masmorra", [P("campones", .65, "senta@0", "triste@0", "fala@.1", barba=True), P("monge", .25, "segura@.2", prop="pena")], mov="pan_esquerda", luz=[(.45, .5, .14)])),
    ("de cidade em cidade.", M("europa", cam=[3, 44.5, 12, 50], rotas=[rota("Châtel", "Basileia", "Freiburg", "Estrasburgo", carga="caravana", dur=.8)], cid=[cid("Châtel", True, 0), cid("Basileia", em=.3), cid("Freiburg", em=.5), cid("Estrasburgo", em=.7)])),
    ("que você pare comigo.", C("atelie", [P("narrador", .5, "anda=0.45@0-.3", "aponta@.5", fala=True)])),
    ("virou sentença de morte.", C("cartorio", [P("nobre", .3, "segura@.2", prop="pergaminho"), P("senador", .72, "olha@.3", "bravo@.6")])),
    ('"um deles confessou".', C("conselho", [P("senador", .25, "segura@.1", "fala@.4", prop="pergaminho", fala=True), P("nobre", .55, "bravo@.6"), P("campones", .83, "assusta@.7")], mov="pan_direita")),
    ("Bebiam a mesma água.", C("poco", [P("mercador", .25, "segura@.3", "triste@.5", barba=True), P("campones", .55, "anda=0.62@0-.5"), P("dama_1900", .85, "triste@.6")])),
    ("em julho e em setembro.", A("Pope Clement VI papal bull document 1348", "poeira", "Bulas de Clemente VI", "Julho e setembro de 1348", False)),
    ("Freiburg.", M("europa", cam=[4, 45, 12, 50], cid=[cid("Basileia", True, .5), cid("Freiburg", True, .7)], areas=[area([[5.5, 46.5], [10, 46.5], [10, 49.5], [6, 49.5]], "cinza", "pouco obedecidas", .1)])),
    (None, M("europa", cam=[3, 44, 14, 52], rotas=[rota("Genebra", "Basileia", "Estrasburgo", (10, 50), carga="caravana", dur=.6)], areas=[area([[5, 43], [10, 43.5], [9, 45.5], [4, 45]], "vermelho", "peste", .3)])),
])

# 24 A cidade onde a peste não estava
B.append([
    ("e quarenta e nove.", M("europa", "Estrasburgo", "Fevereiro de 1349", cam=[4, 46, 12, 51], cid=[cid("Estrasburgo", True, .3)])),
    ("E havia quem resistisse a ele.", C("estrasburgo", [P("campones", .3, "assusta@.3", "bravo@.6"), P("senador", .72, "cruza_bracos@.6")], part="neve")),
    ("se recusou a perseguir os judeus.", C("conselho", [P("senador", .5, "entra<esquerda@0-.3", "nega@.5", "cruza_bracos@.7", fala=True), P("nobre", .18, "bravo@.4"), P("mercador", .83, "concorda@.6")], "Peter Schwarber", "Conselho de Estrasburgo", True)),
    ("não via culpa neles.", C("conselho", [P("senador", .35, "nega@.3", fala=True), P("monge", .75, "pensa@.5")], mov="pan_direita")),
    ("dizendo não.", C("estrasburgo", [P("senador", .2, "nega@.3", "cruza_bracos@.5"), P("dama_1900", .52, "nega@.5"), P("operario", .83, "nega@.7")], part="neve")),
    ("Colocaram outro no lugar.", C("conselho", [P("senador", .3, "sai>esquerda@.2-.7", "triste@0"), P("nobre", .6, "entra<direita@.3-.7", "aponta@.75", "bravo@.3"), P("cavaleiro", .85, "bravo@0", prop="lanca")])),
    ("levada ao próprio cemitério e assassinada.", I("an old Jewish cemetery covered in snow at dawn, weathered stones and bare trees, completely empty, solemn silence", "old Jewish cemetery snow", "neve", "14 de fevereiro de 1349", "Dia de São Valentim", mov="zoom_in", neb=True, imp=True)),
    ("cerca de dois mil mortos.", C("cartorio", [P("monge", .5, "segura@.2", "triste@.5", prop="pena", cabelo="grisalho")], "≈ 2.000 mortos", "Crônica escrita décadas depois", True, neb=True)),
    ("foi poupado.", C("estrasburgo", [P("monge", .3, "segura@.3", prop="livro"), P("dama_1900", .72, "triste@0", "pensa@.5")], part="neve", mov="pan_esquerda")),
    ("ofício, vizinho.", C("lar", [P("mercador", .25, "feliz@0", "segura@.3", barba=True), P("dama_1900", .55, "feliz@0", "ri@.4"), P("estudante", .83, "acena@.6")], "Moravam ali", None, True, luz=[(.5, .55, .16)])),
    ("que não tinha chegado.", C("estrasburgo", [P("campones", .3, "triste@.5", "sai>esquerda@.6-.95"), P("narrador", .72, "aponta@.2", fala=True)], part="neve", neb=True)),
    ("do mesmo jeito.", M("europa", cam=[4, 45, 12, 51], cid=[cid("Estrasburgo", True, 0)], areas=[area([[5, 46], [11, 46.5], [11, 50], [5, 50]], "vermelho", "a peste chega", .2)], rot=[rt("meses depois", 8, 45, em=.4)])),
    ("dezesseis mil mortos.", C("cartorio", [P("monge", .4, "segura@.2", prop="pergaminho", cabelo="grisalho"), P("cientista", .75, "triste@.5")], "≈ 16.000 mortos", "Mesmo relato", True)),
    (None, C("cartorio", [P("monge", .45, "segura@.1", "olha@.6", prop="pena", cabelo="grisalho")], mov="zoom_in", luz=[(.2, .5, .15)])),
])

# 25 A linha que o cronista escreveu
B.append([
    ("devia dinheiro a judeus.", C("mercado", [P("nobre", .3, "segura@.2", "triste@0", prop="saco_moedas"), P("mercador", .72, "segura@.4", prop="pergaminho", barba=True)], "Estrasburgo", "1349", part="neve")),
    ("as dívidas foram canceladas.", C("conselho", [P("nobre", .3, "comemora@.5", "feliz@.4", prop="pergaminho"), P("senador", .72, "concorda@.3")])),
    ("não teriam sido mortos.", C("cartorio", [P("monge", .5, "segura@.1", "fala@.2", prop="pena", cabelo="grisalho", fala=True)], "“Foi o dinheiro”", "O cronista de Estrasburgo", True, luz=[(.2, .5, .15)])),
    ("precisa ser dita.", C("atelie", [P("narrador", .5, "pensa@.1", "concorda@.5", fala=True)])),
    ("vinha de séculos.", C("praca_alema", [P("monge", .2, "aponta@.3", "bravo@0"), P("campones", .52, "bravo@.4"), P("dama_1900", .83, "assusta@.6")], neb=True)),
    ("Precisou do medo.", C("rua", [P("campones", .4, "assusta@.2"), P("operario", .72, "assusta@.5")], part="brasas")),
    ("com uma confissão arrancada.", C("masmorra", [P("nobre", .35, "segura@.3", prop="pergaminho"), P("cavaleiro", .75, "cruza_bracos@.5")], mov="pan_direita")),
    ("se o boato fosse verdade.", C("mercado", [P("nobre", .3, "segura@.2", "feliz@.4", prop="saco_moedas"), P("mercador", .72, "olha@.3", "comemora@.6")])),
    ("a do cobertor.", C("celeiro", [P("narrador", .5, "aponta@.3", fala=True)], "A morte que ninguém escolheu", None, True, neb=True)),
    ("Não tem assinatura.", I("the empty dark hold of a ship with grain sacks and a folded old blanket lit by a single shaft of light", "ship cargo hold painting", "poeira", mov="zoom_out")),
    ("tem dívida perdoada.", C("conselho", [P("senador", .25, "segura@.1", prop="pergaminho"), P("nobre", .55, "aponta@.4", "bravo@0"), P("narrador", .85, "aponta@.2", fala=True)], "A morte que alguém escolheu", None, True)),
    ("atrás da primeira.", C("conselho", [P("senador", .3, "sai>esquerda@.4-.95"), P("nobre", .62, "anda=0.45@.3-.8"), P("narrador", .87, "nega@.5", fala=True)], neb=True)),
    (None, I("snow falling over an old stone city wall and an empty quiet square in medieval Strasbourg at blue hour", "Strasbourg medieval view engraving", "neve", mov="zoom_out")),
])

# 26 O rei que não largou o cerco
B.append([
    ("de Caffa?", M(MAR_NEGRO, cid=[cid("Caffa", True, .3)], areas=[area([[33.5, 45], [36, 45], [36, 46], [34, 46]], "cinza", "cerco", .5)])),
    ("se repete em Gibraltar.", M("iberia", "Gibraltar", "Março de 1350", cid=[cid("Gibraltar", True, .3)], cam=[-8, 35, -3, 38.5])),
    ("no meio das barracas.", C("gibraltar", [P("rei", .2, "aponta@.2", "bravo@0", barba=True), P("cavaleiro", .52, "senta@.5", "triste@.5"), P("cavaleiro", .83, "assusta@.7", prop="lanca")], "Afonso XI", "Rei de Castela", True, part="poeira")),
    ("Nem coroa nem exército seguraram.", C("gibraltar", [P("rei", .45, "cruza_bracos@.1-.35", "triste@.4", "senta@.5", barba=True), P("cavaleiro", .78, "triste@.7", prop="bandeira")], neb=True, mov="zoom_out")),
    ("e na Inglaterra.", M("europa", paises=[pais("França", "vermelho", None, .4), pais("Espanha", "vermelho", None, .5), pais("Portugal", "vermelho", None, .6), pais("Reino Unido", "vermelho", None, .7)], rot=[rt("junho de 1348", -12, 48, em=.3)])),
    ("pro norte e pro leste.", M("europa", paises=[pais("França,Espanha,Portugal,Reino Unido", "vermelho")], rotas=[rota("Paris", (10, 53.5), (18, 59), carga=None, em=.1), rota((10, 53.5), (24, 55), carga=None, em=.4)])),
    ("e a Moscou.", M([-12, 34, 50, 66], cid=[cid("Moscou", True, .6)], rotas=[rota((24, 55), (31.3, 58.5), "Moscou", carga=None, dur=.6)], rot=[rt("1352–1353", 36, 60, em=.4)])),
    ("de não esquecer ninguém.", M([-12, 30, 50, 66], cid=[cid("Caffa", True, 0), cid("Moscou", True, 0)], rotas=[rota("Caffa", "Constantinopla", "Messina", "Marselha", "Londres", (10, 58), "Moscou", carga=None, dur=.8)])),
    ("contar quem tinha ficado.", C("aldeia", [P("campones", .25, "entra<esquerda@0-.3", "olha@.5"), P("dama_1900", .6, "olha@.4", "triste@.6"), P("monge", .85, "segura@.3", prop="livro")], "5 a 6 anos de viagem", None, True, part="folhas")),
    ("por causa dessa conta.", C("atelie", [P("cientista", .28, "aponta@.3", "bravo@.3", fala=True), P("cientista", .72, "nega@.5", "bravo@.5", cabelo="castanho")])),
    (None, C("atelie", [P("narrador", .5, "aponta@.3", "surpreso@.6", fala=True)])),
])

# 27 Perguntaram pro pólen
B.append([
    ("Quantos morreram?", M("europa", "Europa", "1347–1353", paises=[pais("França,Itália,Alemanha,Espanha,Reino Unido,Polônia", "cinza", None, .2)])),
    ("é menos arrumada.", C("aldeia", [P("narrador", .5, "anda=0.55@0-.5", "nega@.6", fala=True)], "“Metade da Europa”?", None, True, part="folhas")),
    ("numa edição recente.", C("biblioteca", [P("cientista", .4, "segura@.2", "aponta@.6", prop="livro", cabelo="grisalho", barba=True, fala=True), P("estudante", .75, "surpreso@.7")], "≈ 60% a 65%", "Ole Benedictow", True)),
    ("cerca de um terço.", C("atelie", [P("cientista", .3, "nega@.3", fala=True), P("cientista", .72, "pensa@.5", cabelo="loiro")], "≈ 1/3 ou mais", "Outras estimativas", True)),
    ("de pessoas.", C("aldeia", [P("campones", .2, "triste@0"), P("dama_1900", .5, "sai>direita@.3-.9", "triste@0"), P("operario", .8, "olha@.5")], neb=True, mov="pan_esquerda")),
    ("improvável: o pólen.", I("golden pollen grains floating over a still lake, seen very close up with a countryside behind", "pollen grains microscope", "poeira", "2022", "A testemunha: o pólen", mov="zoom_in")),
    ("de lagos e pântanos.", C("lago", [P("cientista", .3, "segura@.4", "olha@.6"), P("estudante", .72, "entra<direita@0-.4", "aponta@.7")], part="folhas")),
    ("em vinte e uma regiões.", M("europa", rot=[rt("amostra", -5, 53, em=.2), rt("amostra", 8, 47, em=.35), rt("amostra", 20, 52, em=.5), rt("amostra", 16, 62, em=.65), rt("mais de 1.600 amostras", 2, 39, em=.4)])),
    ("ou nem aparece.", M("europa", paises=[pais("França,Itália,Suécia", "vermelho", "queda", .2), pais("Polônia,Espanha,Irlanda", "verde", "pouco ou nada", .6)])),
    ("não conta gente.", C("lago", [P("cientista", .3, "aponta@.2"), P("cientista", .72, "nega@.5", "cruza_bracos@.7", barba=True, fala=True)])),
    ("que a Europa já conheceu, em proporção.", C("aldeia", [P("narrador", .5, "concorda@.2", "aponta@.6", fala=True)], mov="zoom_out", part="folhas")),
    ("quase escapou.", M("europa", areas=[area([[7, 42], [13, 41], [14, 45], [8, 46]], "vermelho", "quase acabou", .2), area([[15, 49], [23, 49], [23, 54], [15, 54]], "verde", "quase escapou", .6)])),
    ("o que veio depois.", C("lago", [P("narrador", .35, "pensa@.2", fala=True), P("campones", .72, "acena@.6")])),
    (None, C("colheita", [P("campones", .45, "entra<esquerda@0-.4", "surpreso@.6", "olha@.8")], part="poeira", mov="pan_direita")),
])

# 28 O preço de um braço
B.append([
    ("um cálculo simples.", C("colheita", [P("campones", .5, "olha@.2", "pensa@.5")], "Inglaterra", "Junho de 1349", part="poeira")),
    ("pouca gente pra colher.", M("gra_bretanha", paises=[pais("Reino Unido", "ouro", None, .1)], cid=[cid("Londres", True, .4)])),
    ("Agora sobra enxada.", C("colheita", [P("campones", .3, "segura@.2"), P("operario", .72, "olha@.3", "surpreso@.6")], mov="pan_direita", part="folhas")),
    ("logo ali que paga.", C("colheita", [P("campones", .2, "cruza_bracos@.2", fala=True), P("nobre", .52, "bravo@.4", "nega@.5"), P("nobre", .84, "acena@.6", "feliz@.5", prop="saco_moedas")])),
    ("por decreto.", C("corte", [P("rei", .4, "aponta@.5", "bravo@.4", barba=True), P("nobre", .75, "comemora@.3")], "Eduardo III", "Rei da Inglaterra", True)),
    ("Congelou.", A("Statute of Labourers 1351 manuscript", "poeira", "Ordenança dos Trabalhadores", "1349", False)),
    ("já conta como tinha funcionado a primeira.", C("corte", [P("rei", .3, "segura@.2", "bravo@.3", prop="pergaminho", barba=True), P("narrador", .72, "ri@.6", fala=True)])),
    ("momento de falar de aumento.", C("hoje", [P("terno", .3, "cruza_bracos@.5", "aponta@.2", fala=True), P("estudante", .72, "triste@.6", "surpreso@.3")], part="poeira", mov="pan_esquerda")),
    ("ainda discutem.", C("atelie", [P("cientista", .3, "pensa@.2"), P("cientista", .72, "nega@.5", cabelo="ruivo")])),
    ("escondida nessa lei.", C("colheita", [P("campones", .35, "segura@.3", "olha@.5"), P("narrador", .75, "aponta@.4", fala=True)])),
    ("o que não tá acontecendo.", C("corte", [P("rei", .3, "assusta@.5", barba=True), P("campones", .72, "entra<direita@0-.4", "cruza_bracos@.5")])),
    ("podia dizer não.", C("colheita", [P("campones", .5, "nega@.3", "cruza_bracos@.6", "feliz@.8")], mov="zoom_in", part="folhas")),
    (None, C("cidade", [P("campones", .2, "comemora@.4"), P("operario", .5, "aponta@.55", fala=True), P("dama_1900", .82, "concorda@.7")], part="folhas", mov="pan_direita")),
])

# 29 No tempo de Adão
B.append([
    ("e cinquenta e oito.", M("europa", "França", "1358", cam=[-3, 45, 8, 51], paises=[pais("França", "ouro", None, .2)])),
    ("conhecida como Jacquerie.", C("revolta", [P("campones", .2, "entra<esquerda@0-.4", "bravo@0", prop="tocha"), P("campones", .48, "aponta@.4", "bravo@0", prop="lanca"), P("nobre", .82, "assusta@.5", "sai>direita@.7-.98")], "Jacquerie", "Revolta camponesa", True, part="brasas")),
    ("saqueando aldeia.", C("aldeia", [P("cavaleiro", .3, "entra<esquerda@0-.4", "aponta@.5", prop="espada"), P("campones", .72, "assusta@.3")], "Guerra dos Cem Anos", None, True, part="brasas")),
    ("que a peste tinha sacudido.", C("revolta", [P("campones", .3, "cruza_bracos@.3"), P("narrador", .75, "pensa@.5", fala=True)])),
    ("e das grandes.", M("gra_bretanha", paises=[pais("Reino Unido", "vermelho", None, .4)], cid=[cid("Londres", True, .5)], rot=[rt("1381", 1.5, 53.5, em=.6)])),
    ("atravessadas na garganta.", C("londres_r", [P("campones", .18, "entra<esquerda@0-.3", "bravo@0"), P("operario", .42, "entra<esquerda@.15-.5", prop="tocha"), P("campones", .66, "bravo@.6", prop="bandeira"), P("dama_1900", .88, "comemora@.7")], part="brasas", mov="pan_direita")),
    ("padre rebelde, John Ball.", C("londres_r", [P("monge", .5, "entra<esquerda@0-.4", "aponta@.6", fala=True, barba=True)], "John Ball", "Padre rebelde", True)),
    ("pelos cronistas, com variações.", A("John Ball preaching Froissart chronicle miniature", "poeira", "John Ball", "Crônica de Froissart", mov="pan_direita")),
    ("quem era o nobre?", I("Adam digging the soil with a spade and Eve spinning wool with a distaff in a simple garden field, medieval storybook scene", "Adam digging Eve spinning medieval manuscript", "folhas", mov="zoom_in")),
    ("de onde saiu o patrão?", C("londres_r", [P("monge", .28, "fala@.1", "aponta@.4", fala=True, barba=True), P("campones", .6, "pensa@.5"), P("nobre", .85, "surpreso@.7")])),
    ("A revolta foi derrotada.", C("corte", [P("rei", .35, "aponta@.3", "bravo@.2"), P("monge", .72, "triste@.2", "sai>direita@.5-.95", barba=True)], neb=True)),
    ("andando por aí.", C("cidade", [P("campones", .25, "fala@.2", fala=True), P("operario", .55, "pensa@.4"), P("estudante", .83, "surpreso@.6")], mov="pan_esquerda", part="folhas")),
    ("Ninguém ali fez esse negócio.", C("atelie", [P("narrador", .5, "nega@.3", "cruza_bracos@.7", fala=True)])),
    ("que parecia eterna.", C("revolta", [P("nobre", .3, "assusta@.3", "triste@.6"), P("campones", .72, "comemora@.5")], part="brasas")),
    (None, C("cais", [P("nobre", .3, "pensa@.5"), P("mercador", .72, "aponta@.7", "surpreso@.7")], mov="pan_direita", neb=True)),
])

# 30 O navio espera
B.append([
    ("e setenta e sete.", M(MED, "Ragusa (Dubrovnik)", "Julho de 1377", cam=[13, 39, 23, 45], cid=[cid("Ragusa", True, .3)], rot=[rt("Mar Adriático", 15.5, 43, "mar", .1)])),
    ("igualzinho a Messina.", M(MED, cid=[cid("Ragusa", True, 0), cid("Veneza", em=.3), cid("Messina", em=.5)], rotas=[rota("Veneza", "Ragusa", "Messina", em=.2)])),
    ("Ragusa escolheu a terceira opção.", C("ragusa", [P("senador", .3, "pensa@.1", "aponta@.7"), P("narrador", .72, "pensa@.2", fala=True)], "Atraca, manda embora ou...?", None, True)),
    ("Espera.", I("a medieval ship anchored alone outside the walls of Dubrovnik, waiting on calm blue water", "Dubrovnik old harbor painting", "poeira", mov="zoom_in", neb=True)),
    ("antes de entrar.", C("ragusa", [P("senador", .3, "aponta@.3", "nega@.6", fala=True), P("mercador", .72, "senta@.5", "concorda@.7")], "30 dias", "O isolamento", True)),
    ("dar tempo ao tempo.", C("ragusa", [P("mercador", .25, "senta@0", "olha@.3"), P("operario", .55, "cruza_bracos@.3"), P("monge", .83, "acena@.6")], mov="pan_direita")),
    ("a gente usa até hoje: quarentena.", A("Dubrovnik 1377 quarantine decree document", "poeira", "Trentino → quarentena", "De 30 para 40 dias")),
    ("nasceu com trinta.", C("ragusa", [P("narrador", .5, "surpreso@.2", "ri@.6", fala=True)])),
    ("o Lazzaretto Nuovo.", C("lazareto", [P("senador", .3, "aponta@.4"), P("operario", .72, "entra<direita@0-.4", "segura@.5")], "Lazzaretto Nuovo", "Veneza · século XV", True, neb=True)),
    ("no ar podre.", C("lazareto", [P("cientista", .35, "pensa@.2", barba=True), P("monge", .72, "olha@.4", "nega@.7")], neb=True, mov="pan_esquerda")),
    ("quanto tempo a gente espera.", C("lazareto", [P("mercador", .25, "senta@0"), P("senador", .65, "aponta@.3-.6", "concorda@.75", fala=True)])),
    ("da história inteira.", C("ragusa", [P("narrador", .5, "anda=0.45@0-.4", "comemora@.6", fala=True)])),
    ("ainda devastou Londres.", M("europa", cid=[cid("Londres", True, .5)], rot=[rt("1665", 2.5, 53.5, em=.6)], rotas=[rota("Ragusa", "Marselha", "Londres", carga=None)])),
    ("sem precisar de um culpado.", A("Lazzaretto Nuovo Venice island", "poeira", "A regra sem culpado", None, mov="pan_direita")),
    (None, M("mundo", rotas=[rota((-9, 38.7), (-25, 15), "Santos", dur=.7)], cid=[cid("Santos", True, .6)])),
])

# 31 Duzentos réis por rato
B.append([
    ("A peste desembarca no Brasil, pelo porto.", C("santos", [P("operario", .25, "segura@.3"), P("cavalheiro_1900", .55, "surpreso@.5"), P("dama_1900", .83, "assusta@.7")], "Santos", "1899")),
    ("ao Rio de Janeiro.", M("brasil", cid=[cid("Santos", True, 0, "esquerda"), cid("Rio de Janeiro", True, .4)], rotas=[rota("Santos", "Rio de Janeiro", em=.2)], cam=[-52, -28, -38, -19])),
    ("muito mais recente.", C("santos", [P("narrador", .35, "nega@.3", fala=True), P("cientista", .72, "concorda@.6")], "Outra pandemia", "Mesma bactéria", True)),
    ("já era suspeito oficial.", C("guiche", [P("cientista", .4, "aponta@.4", bigode=True), P("cavalheiro_1900", .75, "surpreso@.6")])),
    ("e declara guerra.", C("rio", [P("cientista", .45, "entra<esquerda@0-.4", "aponta@.6", "bravo@.6", fala=True, bigode=True)], "Oswaldo Cruz", "Saúde pública", True)),
    ("Duzentos réis cada um.", C("guiche", [P("terno", .3, "segura@.2", prop="moeda"), P("operario", .72, "entra<direita@0-.3", "feliz@.5")], "200 réis", "Por rato morto", True, part="moedas")),
    ("pra onde isso vai.", C("rio", [P("operario", .35, "ri@.4", "pensa@.1"), P("narrador", .75, "concorda@.5", fala=True)])),
    ("revendia pro governo.", C("rio", [P("operario", .2, "segura@.2", "anda=0.35@.3-.7", prop="saco_moedas"), P("campones", .6, "feliz@.2"), P("terno", .85, "olha@.5")], "O ratoeiro", "Nova profissão", True, mov="pan_direita")),
    ("em outras cidades.", M("brasil", cid=[cid("Rio de Janeiro", True, 0)], rotas=[rota((-43.9, -19.9), "Rio de Janeiro", carga="caravana"), rota("Santos", "Rio de Janeiro", em=.35)], cam=[-52, -28, -38, -17])),
    ("Criando!", C("quintal", [P("operario", .35, "segura@.2", "feliz@.3"), P("dama_1900", .72, "assusta@.6", "bravo@.7")])),
    ("vender epidemia no guichê.", C("quintal", [P("operario", .4, "feliz@0", "acena@.2", "sai>direita@.5-.95", prop="saco_moedas")], mov="pan_direita")),
    ('a "Rato, rato".', A("charge ratos Oswaldo Cruz revista 1904", "poeira", "“Rato, rato”", "Charge e música da época")),
    ("no seu momento mais sombrio.", C("rio", [P("cavalheiro_1900", .3, "ri@.3", bigode=True), P("operario", .72, "comemora@.4", prop="saco_moedas")], part="moedas")),
    ("funcionou.", C("guiche", [P("cientista", .35, "comemora@.4", bigode=True), P("narrador", .75, "surpreso@.3", fala=True)])),
    ("em mil novecentos e nove.", C("rio", [P("cientista", .4, "segura@.2", "feliz@.6", prop="pergaminho", bigode=True), P("dama_1900", .75, "feliz@.7")], "49 → menos de 2", "Mortes por 100 mil · 1903–1909", True)),
    ("no lugar certo.", A("Oswaldo Cruz photograph 1900s", "poeira", "Oswaldo Cruz", None)),
    (None, C("santos", [P("cientista", .3, "aponta@.3", bigode=True), P("operario", .72, "concorda@.5")], mov="pan_esquerda", neb=True)),
])

# 32 O navio de novo (o fio condutor volta)
B.append([
    ("Quem trouxe a morte?", C("hoje", [P("narrador", .5, "entra<esquerda@0-.5", "pensa@.6", fala=True)], "O navio de novo", "Hoje", part="poeira")),
    ("a pedra de Sanmaq.", I(STONE, "Nestorian gravestone Semirechye", "poeira", mov="zoom_out", neb=True)),
    ("por caravana e porto.", M("rota_seda", cid=[cid("Issyk-Kul", True, 0), cid("Caffa", em=.3), cid("Messina", em=.6)], rotas=[rota("Issyk-Kul", (58, 45), "Caffa", carga="caravana"), rota("Caffa", "Constantinopla", "Messina", em=.45)])),
    ("o trigo tenha carregado.", C("celeiro", [P("cientista", .3, "pensa@.3"), P("mercador", .72, "segura@.6", prop="saco_moedas")], neb=True)),
    ("e mataram por causa dele.", C("cidade", [P("nobre", .25, "aponta@.4", "bravo@.4"), P("campones", .55, "aponta@.5", "bravo@.4"), P("mercador", .84, "triste@.6", barba=True)], neb=True, mov="zoom_out")),
    ("com antibiótico dado cedo.", C("lab", [P("cientista", .35, "segura@.2", "feliz@.4", fala=True), P("estudante", .72, "concorda@.6")], "Hoje tem cura", None, True)),
    ("não sabe curar.", C("hoje", [P("estudante", .3, "surpreso@.2"), P("terno", .72, "fala@.1", "aponta@.5", fala=True)], luz=[(.8, .5, .14)])),
    ("escolher uma vítima.", I(SHIP, "medieval galley at sea painting", "poeira", mov="pan_direita", neb=True)),
    ("lá do meio.", C("atelie", [P("narrador", .5, "aponta@.2", "feliz@0", fala=True)])),
    ("Me conta se mudou de ideia.", C("ragusa", [P("narrador", .3, "pensa@.1-.5", "acena@.7", fala=True), P("senador", .72, "olha@.3")])),
    ("esperando a vez.", C("atelie", [P("narrador", .3, "comemora@.1", "aponta@.5", fala=True), P("estudante", .72, "entra<direita@0-.3", "comemora@.5")], mov="pan_esquerda")),
    (None, I("the ancient Roman city of Pompeii with Mount Vesuvius erupting behind it, people hurrying through the street, dramatic sky", "Pompeii eruption painting", "brasas", "Pompeia", "Já no canal", mov="zoom_in")),
])


# ------------------------------------------------------------------ montagem
def cortar(texto, cenas, n_bloco):
    pos, saida = 0, []
    for j, (fim, visual) in enumerate(cenas, 1):
        if fim is None:
            assert j == len(cenas), f"bloco {n_bloco}: None fora da última cena"
            corte = len(texto)
        else:
            i = texto.find(fim, pos)
            assert i >= 0, f"bloco {n_bloco}, cena {j}: trecho não encontrado: {fim!r}"
            corte = i + len(fim)
            assert corte < len(texto) and texto[corte] == " ", f"bloco {n_bloco}, cena {j}: corte no meio de palavra: {fim!r}"
        narracao = texto[pos:corte]
        assert narracao.strip() == narracao and narracao, f"bloco {n_bloco}, cena {j}: narração vazia ou com espaço sobrando"
        saida.append({"narracao": narracao, "visual": visual})
        pos = corte + 1
    assert " ".join(c["narracao"] for c in saida) == texto, f"bloco {n_bloco}: texto diferente do original"
    return saida


def resumo(v):
    t = v["tipo"]
    if t == "cena_animada":
        chave = next(k for k, x in CEN.items() if x == v["cenario"])
        base = f"bonecos ({chave}): " + ", ".join(p["figurino"] for p in v["personagens"])
    elif t == "mapa_animado":
        itens = [c["nome"] for c in v.get("cidades", [])] + [r["texto"] for r in v.get("rotulos", [])]
        itens += [n for p in v.get("paises", []) for n in p["nomes"]]
        base = "mapa: " + (", ".join(itens) or str(v["regiao"])) + (" (com rota)" if v.get("rotas") else "")
    elif t == "ilustracao":
        base = "ilustração: " + v["cena"]
    else:
        base = "arquivo: " + v["busca"]
    ti = v.get("titulo_inferior")
    if ti:
        base += f" [faixa: {ti['titulo']}" + (f" / {ti['subtitulo']}" if ti.get("subtitulo") else "") + "]"
    return base + (" [IMPACTO]" if v.get("impacto") else "")


def main():
    roteiro = json.loads((AQUI / "roteiro.json").read_text(encoding="utf-8"))
    assert len(roteiro["blocos"]) == len(B), f"{len(roteiro['blocos'])} blocos no roteiro, {len(B)} no visual"
    blocos, md = [], ["# Storyboard: Peste Negra (documentário, sábado 02/01)", ""]
    avisos = []
    for n, (orig, cenas) in enumerate(zip(roteiro["blocos"], B), 1):
        prontas = cortar(orig["texto"], cenas, n)
        blocos.append({"capitulo": orig["capitulo"], "cenas": prontas})
        md += [f"## {n}. {orig['capitulo']}", ""]
        for j, c in enumerate(prontas, 1):
            palavras = len(c["narracao"].split())
            if palavras > 50:
                avisos.append(f"bloco {n}, cena {j}: {palavras} palavras (mais de ~20 s)")
            md.append(f"{j}. (~{palavras / 2.5:.0f} s) \"{c['narracao'][:60]}\" — {resumo(c['visual'])}")
        md.append("")

    visuais = [c["visual"] for b in blocos for c in b["cenas"]]
    total = len(visuais)
    conta = {t: sum(v["tipo"] == t for v in visuais) for t in ("cena_animada", "mapa_animado", "ilustracao", "imagem")}
    imagens_ia = len({v["cenario"] for v in visuais if v["tipo"] == "cena_animada"}) + len(
        {v["cena"] for v in visuais if v["tipo"] == "ilustracao"})
    linha = (f"{total} cenas: " + ", ".join(f"{t} {q} ({100 * q / total:.0f}%)" for t, q in conta.items())
             + f"; {imagens_ia} imagens de IA únicas; {sum(bool(v.get('impacto')) for v in visuais)} impactos")
    md[1:1] = ["", linha, "", "Fio condutor: o navio no horizonte (blocos 2, 12, 32) e a pedra de Sanmaq (blocos 5, 32), "
               "mesma `cena` com movimento variado. Sem telas de texto. Trilha: misterio. sintetico_realista: false."]

    saida = {"musica_humor": "misterio", "sintetico_realista": False, "blocos": blocos}
    (AQUI / "blocos.json").write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")
    (AQUI / "06-storyboard.md").write_text("\n".join(md), encoding="utf-8")
    print(linha)

    sys.path.insert(0, str(RAIZ))
    from pipeline.animar import erros_cena
    from pipeline.validar import _erros_animacao
    erros = [e for i, b in enumerate(blocos, 1) for j, c in enumerate(b["cenas"], 1)
             for e in erros_cena(c["visual"], f"bloco {i}, cena {j}")]
    erros += _erros_animacao({"canal": "historia", "blocos": blocos})
    for a in avisos:
        print("aviso:", a)
    if erros:
        print("ERROS:\n- " + "\n- ".join(erros))
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
