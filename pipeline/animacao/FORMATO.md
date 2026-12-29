# Cenas animadas em código (canais com `estilo.animado: true` — Ouro & Império, Marca-Página e Mapeado)

Cada canal tem o seu visual (`estilo.tema_animacao` no config): Ouro = papel antigo e ouro; Marca-Página = vinho,
dourado e letra serifada; Mapeado = quadro branco, tinta azul, laranja e letra de mão. O formato das cenas é o mesmo.

Estilo de referência: documentário animado (mapas de papel antigo com mar azul, marcadores laranja que brilham,
rotas tracejadas que se desenham, títulos grandes com linha dourada, grão de papel). Tudo é desenhado por
`cena.html` quadro a quadro; o motor põe os efeitos sonoros sozinho (sopro na entrada, batida grave na tarja grande; sem pop nem plim).

**Tempos:** todo campo `em` é a **fração da cena** (0 = começo, 1 = fim) em que o item aparece. Pode omitir:
os itens entram escalonados sozinhos, na ordem da lista. Use `em` para casar com a palavra da narração
(ex.: a cidade citada no fim da frase → `"em": 0.7`).

## `mapa_animado`
```json
{ "tipo": "mapa_animado",
  "regiao": "mediterraneo",                 // nome pronto ou [lon_min, lat_min, lon_max, lat_max]
  "camera_para": "italia",                  // opcional: a câmera viaja até aqui (zoom)
  "camera_em": 0.4,                         // opcional: quando a câmera começa (fração)
  "paises": [ { "nomes": ["Itália"], "cor": "ouro", "rotulo": "Roma", "em": 0.1 } ],
  "areas":  [ { "pontos": [[-9,36],[3,51],[29,46],[36,30],[10,32]], "cor": "vermelho", "rotulo": "Império Romano" } ],
  "cidades": [ { "nome": "Alexandria", "lon": 29.9, "lat": 31.2, "destaque": true, "lado": "esquerda" } ],
  "rotas":  [ { "pontos": [[29.9,31.2],[22,34.5],[12.3,41.7]], "carga": "navio" } ],
  "rotulos": [ { "texto": "Mar Mediterrâneo", "lon": 18, "lat": 34.2, "tipo": "mar" },
               { "texto": "trigo do Egito", "lon": 31, "lat": 28.5, "tipo": "destaque" } ],
  "titulo_inferior": { "titulo": "Roma, 100 d.C.", "subtitulo": "O império que vivia de trigo" } }
```
- **Regiões prontas:** mundo, europa, mediterraneo, oriente_medio, america_sul, brasil, america_norte, asia, africa,
  china, india, atlantico, escandinavia, caribe, italia, iberia, gra_bretanha, egito, grecia, rota_seda, indico, japao.
- **paises:** fronteiras de HOJE (Natural Earth). Nomes em português comum ("Itália", "Reino Unido", "Pérsia" = Irã)
  ou em inglês do Natural Earth ("Italy"). Servem para "onde fica hoje". **Para impérios e reinos antigos use `areas`**
  (polígono aproximado em [lon, lat], 5 a 15 pontos; o motor recorta no litoral sozinho e a área cresce do centro).
- **cores:** ouro, cinza, vermelho, verde, azul, roxo, laranja, marrom (ou um rgba). Cinza = ocupado/inimigo,
  ouro = o protagonista do vídeo, vermelho/azul = dois lados de uma disputa.
- **cidades:** ponto preto com nome; `destaque: true` = brilho laranja pulsando (a cidade de que a narração fala).
  `lado: "esquerda"` põe o nome à esquerda (cidade perto da borda direita).
- **rotas:** linha tracejada que se desenha; `carga`: navio, moeda, caravana (ou nada = seta no fim).
  `duracao` (fração, padrão 0.4) = quanto tempo leva para desenhar.
- **rotulos:** `tipo`: pais (grande, padrão), mar (espaçado, azul-claro), destaque (laranja, curto: o recurso/fato).
- **Continuidade:** como o mapa mental do Mapeado, repita o MESMO mapa em cenas seguidas acrescentando itens
  (cena 1: só a região; cena 2: + a cidade; cena 3: + a rota). Fica parecendo um mapa só que vai se construindo.

## Linguagem de movimento (skills `motion-art-direction` e `animation-principles`)
Documentário editorial: calmo, com picos nos momentos certos. Entradas com desaceleração (`expo.out`/`power3.out`),
saídas aceleradas (`power2.in`), câmera `sine.inOut`; unidade de 0,4 s; cascata de 0,06 s; **um só destaque por
quadro**; nada de quique (overshoot) em tema sério; 0,3 s de pausa depois de cada batida. O motor já aplica isso:
os agentes escolhem O QUE se move e QUANDO (`em`), não as curvas.

Som: o motor não toca mais "pop", "cha-ching" nem plim. Só um sopro curto na entrada de mapa, gráfico e linha do
tempo, a batida grave da tarja grande e o `ambiente` que a cena pedir.

## `grafico` (skills `chart-animation` e `animated-infographic`)
Desenhado **sobre uma imagem** (escurecida e desfocada): dê uma `cena` (em inglês, como numa ilustração) com o fundo que combina com o dado — ex.: praça vazia na peste, convés do navio — senão o motor usa a imagem da cena anterior: o gráfico vive dentro do vídeo, nunca numa
tela chapada. O assunto ocupa o quadro, no máximo 6 palavras, o valor anima com curva.
```json
{ "tipo": "grafico", "grafico": "pictograma", "total": 30, "destaque": 10,
  "titulo": "Europa · 1347–1351", "legenda": "pelo menos 1 em cada 3 morreu", "ambiente": "vento" }
```
```json
{ "tipo": "grafico", "grafico": "barras", "titulo": "A bordo × lugares nos botes", "sufixo": "",
  "itens": [ { "rotulo": "A bordo", "valor": 2224 }, { "rotulo": "Nos botes", "valor": 1178, "destaque": true } ] }
```
- **pictograma:** `total` bonecos (10–60) aparecem em cascata; `destaque` deles escurecem em vermelho e caem. Para
  proporções de gente ("1 em cada 3", "metade do exército").
- **barras:** 2 a 5 itens que crescem um depois do outro, valores contando; `destaque: true` = vermelho. Para comparar.
- No máximo **8% das cenas** (o validador cobra), só para o número que o espectador precisa guardar.

## `linha_tempo` (nova, desde 29/12)
```json
{ "tipo": "linha_tempo",
  "eventos": [ { "ano": "1347", "texto": "Sicília", "em": 0.05 }, { "ano": "1348", "texto": "Paris e Londres", "em": 0.38 },
               { "ano": "1349", "texto": "Noruega", "em": 0.72 } ] }
```
Sobre uma imagem (mesma regra: `cena` própria, ex.: mapa antigo sobre a mesa; senão a cena anterior): um traço dourado avança e cada marco acende quando a narração fala a data (`em`); o anterior
apaga um pouco. 2 a 6 eventos, texto de até 4 palavras. Conta junto com `grafico` no limite de 8%.

## `ambiente` (qualquer cena)
`vento` (rua, campo, cidade vazia), `mar` (porto, navio, costa), `fogo` (incêndio, batalha, forja), `multidao`
(praça, mercado, corte), `chuva`, `interior` (sala, igreja, palácio). Repita o mesmo ambiente nas cenas seguidas do
mesmo lugar para o som soar contínuo. Sem ambiente = só a narração e a trilha.

## Extras em `ilustracao` e `imagem` (a imagem ganha vida)
Qualquer `ilustracao`/`imagem` aceita, junto com os campos normais:
- `titulo_inferior`: `{ "titulo": "Winston Churchill", "subtitulo": "As memórias da guerra · 1949" }` — o título grande
  com linha dourada (apresentar pessoa, lugar ou data). `"pequeno": true` = versão discreta. A `legenda` antiga vira
  um título pequeno sozinha.
- `particulas`: folhas | poeira | neve | brasas | moedas | chuva.
- `neblina`: true (névoa suave passando).
- `luzes`: `[{ "x": 0.42, "y": 0.6, "raio": 0.15 }]` — brilho tremulando (lampião, vela, fogueira) em fração da tela.
- `movimento`: zoom_in | zoom_out | pan_esquerda | pan_direita | sobe (suave, com aceleração).
- `impacto`: true — clarão branco, soco de zoom e câmera tremendo no começo da cena (vale em qualquer cena animada: imagem, mapa, contador, bonecos). Use na 1ª cena e nos momentos de choque (máx. 4 por vídeo).

Sem nenhum extra, a imagem sai com o zoom de sempre + grão e vinheta (mais rápido de renderizar).

## `cena_animada` — personagens animados (bonecos por código, estilo documentário animado)
```json
{ "tipo": "cena_animada",
  "cenario": "the stone main plaza of Cajamarca in the Andes mountains, 1532",   // o LUGAR, em inglês, sem pessoas (vira a ilustração de fundo)
  "busca_reserva": "Cajamarca plaza Andes",
  "movimento": "zoom_in",
  "personagens": [
    { "figurino": "conquistador", "pele": "clara", "x": 0.45, "olha": "direita", "prop": "espada",
      "acoes": [ { "acao": "aponta", "em": 0.3, "ate": 0.6 }, { "acao": "bravo", "em": 0.3 } ] },
    { "figurino": "inca_nobre", "pele": "morena", "x": 0.7, "olha": "esquerda", "fala": true,
      "acoes": [ { "acao": "entra", "de": "direita", "em": 0, "ate": 0.3 }, { "acao": "assusta", "em": 0.4 } ] } ],
  "titulo_inferior": { "titulo": "Atahualpa", "subtitulo": "Imperador inca" } }
```
- **Todo boneco já é vivo sozinho:** respira, balança a cabeça e pisca. `fala: true` mexe a boca **no ritmo da narração** (use em quem "está falando" na cena; um por cena).
- **figurino:** romano, senador, legionario, rei, rainha, nobre, campones, monge, cavaleiro, conquistador, inca_nobre, inca, mercador, farao, samurai, viking, pirata, soldado_napoleao, soldado_1900, cavalheiro_1900, dama_1900, operario, cientista, terno, estudante, narrador.
- **pele:** clara, media, morena, escura · **cabelo:** preto, castanho, loiro, ruivo, grisalho, branco · `barba`/`bigode`: true.
- **prop** (na mão direita): espada, lanca, pergaminho, pena, saco_moedas, bandeira, tocha, livro, calice, moeda.
- **acoes** (`em`/`ate` = fração da cena): entra, sai, anda, aponta, acena, comemora, cruza_bracos, pensa, segura, assusta, ri, nega, concorda, olha, triste, bravo, surpreso, feliz, fala, cala, senta.
  `entra` (`de`: esquerda/direita) e `sai` (`para`) fazem o boneco andar de verdade; `anda` vai até `x`; `olha` vira para `para`.
  Gestos (aponta, acena, comemora, cruza_bracos, pensa, segura, assusta, triste) voltam ao repouso no `ate`.
  Emoções (bravo, surpreso, feliz, triste) mudam sobrancelhas e olhos.
- **x:** posição horizontal (0 a 1). 1 a 4 bonecos por cena, espaçados (≥ 0,2 de distância). `escala` 0,8–1,3.
- Sem ilustração disponível (cota), o motor desenha um cenário por código (montanhas, deserto, porto, interior ou campo) pelas palavras do `cenario`.
