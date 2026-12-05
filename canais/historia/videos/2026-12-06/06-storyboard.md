# Storyboard — Chernobyl e Goiânia (Ouro & Império, dom 06/12/2026)

Legenda: CA = cena_animada, MA = mapa_animado, IL = ilustracao, IM = imagem de arquivo, CT = contador, LT = linha_tempo, CD = cartão/lista/comparação.
Cuidados: sem vítimas em imagem (bombeiros só de costas, silhuetas ou capacete); Leide só em cartão de texto; nenhuma criança desenhada.
Contadores (5): 36 horas, 10 horas, 20 segundos, meio milhão de liquidadores, 112.800 monitorados.

1. O botão que piorou tudo (12 cenas, abertura em cortes de 1,5 a 3 s): CA sala de controle (botão) > IL botão explode o reator > IL relógio 01h23 (título grande) > IL duas explosões > IL telhado voa > IL caminhões de bombeiros > IL rua vazia > CT 36 horas > MA Moscou x Suécia > CD "o botão explica..." > IL pó azul > IL engajamento.
2. Um teste de segurança (9): MA União Soviética/Chernobyl > CA teste > IL bombas x diesel > IL turbina > IL bicicleta > CA inércia 45 s > IL resfriamento desligado > LT cronograma > CA telefonema.
3. Só mais um pouquinho (9): MA Kiev pede energia > CT 10 horas > IL carro na oficina > IL mecânico do plantão > IL relógio, sem resfriamento > CA troca de turno > CA Diátlov > CD "fator, não causa" > LT 23h04 a 01h23.
4. Meia-noite: a potência some (9): IL painel 720 MW > IL fogueira vira brasa > CA tirando barras > IL esponjas > IL margem encolhe > CA manual sem aviso > IL alarmes > IL panela de pressão > IL botão 01h23min40s.
5. Uma e vinte e três (8): IM esquema RBMK > IL ponta de grafite > IL balde com álcool > IL manômetro no vermelho > IL reator destruído > MA Ignalina 1983 > LT 1983 a 1986 > IL bombeiros a caminho.
6. Os bombeiros (6): IL silhuetas combatendo o fogo > IL radiação invisível > IL capacete ao amanhecer > CD lista 2/28/134 > IL silhuetas rumo ao fogo > IL prédios de Pripyat no sábado.
7. Trinta e seis horas (7): MA Pripyat > LT sábado a domingo > CA ônibus e recado > IL comboio e roda-gigante > MA zona de 30 km (116 mil, 350 mil) > IL engajamento comentário (panela de pressão) > IL engajamento like/inscrição.
8. Quem avisou o mundo (9): IL helicóptero > MA Moscou calada x Suécia > MA Forsmark detecta > IL TV soviética > CT 20 segundos > IL desfile em Kiev > CA escritório (silêncio) > CD lista do que o silêncio custou > IL conta enorme.
9. A conta e a culpa (10): CT meio milhão > IM sarcófago > LT 1986/2019/2025 > CA cientistas debatem > CD lista ONU > IL balança de relatórios > CA relatório de 1986 > IL projeto (1992) > CD projeto ruim + decisão ruim > MA cruza o Atlântico até Goiânia.
10. Um pó azul em Goiânia (8): MA Goiânia 1987 > CA clínica abandonada > CA ferro-velho (Devair) > IL pó azul > CA vizinhos admirando > CD Leide (só texto) > IL clínica abandonada > LT 13/09 a 29/09.
11. Os dezesseis dias (11): CA físico confirma > CT 112.800 > MA Goiânia ao Rio > LT mortes (foco 0) > LT mortes (foco 2) > IL cemitério ao longe > MA Abadia de Goiás > IL placa em memória > CD INES 7 x 5 > IL balança (duas maneiras de crescer).
12. O que liga as duas noites (10): CD comparação das escalas > LT 1983 a 1986 > MA Suécia avisa > CA clínica (ninguém sabia) > IL pó passando de mão em mão > CD o tempo entre perigo e aviso > CD silêncio x desconhecimento > IL engajamento (panela de pressão) > IL engajamento like/inscrição > IM Rua do Ouvidor 1889 (gancho).

Notas ao chamador
- `blocos.json` é uma lista JSON pura, na ordem do roteiro, com `capitulo` igual e narrações que, unidas por espaço, reproduzem o `texto` de cada bloco.
- Não pude rodar `pipeline.validar` (sem acesso a shell). Rode-o depois de montar o `producao.json`: confira sobretudo os mapas com `regiao` e `camera_para` em caixa [lon_min, lat_min, lon_max, lat_max], e a cor "cinza" usada com `paises`.
- Nenhuma imagem sintética realista de pessoa real: tudo em ilustração cartum. `sintetico_realista` pode ficar false.
- Citar IA na descrição. Imagens de arquivo (IM) com licença a conferir na busca: esquema RBMK, sarcófago, Rua do Ouvidor.
