# Storyboard: Guerra do Paraguai (documentário, 2026-12-26)

Cena a cena em `blocos.json` (34 blocos, mesma ordem e capítulos do roteiro).

## Regras de montagem usadas
- Base de `cena_animada`, com `mapa_animado` para lugares e rotas, `contador` e `linha_tempo` para números e datas, e `ilustracao`/`imagem` sempre com partículas, névoa ou luz. Nenhum cartão de texto.
- Capítulos abrem com cartela de lugar e data quando o trecho tem lugar e data.
- `impacto` em 4 cenas: abertura, "o Paraguai que invadiu", aríete no Riachuelo e avanço em Curupaiti.
- Fio condutor: El Cristiano com a mesma `cena` no bloco 2 (zoom_in) e no bloco 34 (zoom_out).
- Acosta Ñu, Curupaiti, cólera, escravidão e San Fernando sem violência gráfica e sem crianças armadas na imagem.

## Bloco a bloco
| # | Capítulo | Visual principal |
|---|---|---|
| 1 | O menor com o maior exército | ataque animado, mapas, contadores de 60 mil e 14 meses, chamada de inscrição |
| 2 | O canhão que era sino | ilustração do El Cristiano, sinos na fundição, Cândido López |
| 3 | O general que voltou de Paris | rio até o Prata no mapa, corredor, López em Paris, Elisa Lynch |
| 4 | Briga no corredor | Uruguai em disputa, mapas da intervenção, debate em bonecos |
| 5 | O passageiro que não tomou posse | rota do Marquês de Olinda, apreensão, linha do tempo |
| 6 | O time sem banco | exército, contadores, mapas de população, banco vazio |
| 7 | Dois dias em Coimbra | forte, rota dos navios, mulheres na muralha |
| 8 | A moça que cortou o cabelo | decreto, voluntários, Jovita Feitosa |
| 9 | Comprar briga com o outro vizinho | mapas de Corrientes, Mitre, reunião secreta |
| 10 | O papel que trancou a porta | tratado, mapas, portas trancadas |
| 11 | A fragata que virou aríete | Riachuelo no mapa, abalroamento, linha do tempo |
| 12 | O imperador voluntário | cerco de Uruguaiana, rendição, porta de saída |
| 13 | O inglês que pediu desculpas | Thornton, Questão Christie, linha do tempo |
| 14 | Londres mandou? | teoria e teste com historiadores, rotas do dinheiro |
| 15 | O segredo que vazou | Londres 1866, cópia do tratado, áreas no mapa |
| 16 | Tuiuti e o príncipe da Bahia | batalha, zuavos, dom Obá |
| 17 | A conversa que não deu em nada | Yataity Corá, pergunta ao público |
| 18 | Lama em Curupaiti | plano, lama, contador das baixas |
| 19 | A mão esquerda | Cândido López pintando, quadros de arquivo |
| 20 | O império que comprou soldados | decreto, libertos, contadores |
| 21 | O inimigo na água | cólera, Ana Néri |
| 22 | A retirada da Laguna | coluna no mapa, retirada, Taunay |
| 23 | O olho no céu | balão, Caxias, Humaitá |
| 24 | O sino cai | passagem de Humaitá, canhão troféu |
| 25 | A mesa de San Fernando | tribunal, cadeiras vazias, medo |
| 26 | Dezembro | Dezembrada no mapa, Avaí, fuga de López |
| 27 | A capital caiu | ocupação, Caxias vai embora |
| 28 | O genro do imperador | Conde d'Eu, Piribebuy, as duas versões |
| 29 | Dezesseis de agosto | planície vazia, bonecos contidos, memorial |
| 30 | Cerro Corá | último acampamento, as duas frases |
| 31 | A conta que não fecha | estimativas em contadores e historiadores |
| 32 | A palavra genocídio | debate, mulheres, mapa das perdas, linha do tempo |
| 33 | A vitória que cobrou juros | retorno do exército, Abolição e República |
| 34 | O que o sino ainda toca | museu em 2026, resposta final, próximo vídeo |

## Pendências antes de montar o `producao.json`
- **Cota de imagens:** quase toda `cena_animada` tem um `cenario` próprio. Somado às ilustrações, o total passa bastante do teto de cerca de 150 imagens de IA. Repetir o mesmo `cenario` (texto idêntico) entre cenas do mesmo bloco antes de produzir.
- **Texto:** conferir por script que a junção das `narracao` (com espaço) é igual ao `texto` de cada bloco. Não foi conferido por script.
- **Validação:** `python -m pipeline.validar` só depois de montar o `producao.json`.
