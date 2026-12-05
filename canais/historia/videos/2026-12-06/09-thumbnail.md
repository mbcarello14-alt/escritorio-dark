# Thumbnail — 2026-12-06 (Chernobyl e Goiânia)

Estilo do canal: documentário animado, layout `topo`, texto = nome do assunto, sem rosto e sem vítima real.

## Conceito 1 (escolhido): ícone do assunto
- Texto: **CHERNOBYL**
- Cena: a roda-gigante enferrujada de Pripyat no centro, gôndolas amarelas vazias, ervas no asfalto, blocos soviéticos e, ao longe, a usina com o telhado destruído e uma coluna fina de fumaça. Céu aberto e calmo no terço de cima. Sem pessoas.
- Gatilho: reconhecimento imediato do assunto mais buscado. A pergunta que desperta: o que aconteceu ali, e por que o título fala em silêncio?
- Honestidade: o vídeo mostra Pripyat, a usina e a evacuação.
- Diferença das últimas 3 thumbs (Napoleão, Nuremberg, Inca): cenário abandonado e vazio, paleta fria e ferrugem, sem exército nem figura humana.

## Conceito 2 (alternativa): a ponte entre as duas tragédias
- Texto: **CHERNOBYL E GOIÂNIA**
- Cena: duas metades, usina soviética com telhado quebrado à esquerda e quintal brasileiro simples à direita; no centro, um recipiente de chumbo aberto sobre uma mesa, brilhando em azul e iluminando os dois lados. Sem pessoas.
- Gatilho: curiosidade pela ligação inesperada entre dois lugares distantes (o pó azul). Testa o lado "Goiânia" do vídeo, que o título já cita.
- Honestidade: o vídeo mostra as duas histórias e o pó azul. Nada de vítimas, Leide ou Devair retratados.

## Escolha
Conceito 1 para o lançamento: nome do assunto forte, busca alta e o visual mais limpo no celular. Se o vídeo for mal em 48 horas, o gestor de tráfego troca para o conceito 2 junto com o título.

## Observação técnica
`layout` está como `topo`, o padrão do Ouro & Império (`pipeline/config/historia.yaml`, bloco `thumbnail`). O `CONTRATO.md` lista só esquerda, direita e centro. Se o `python -m pipeline.validar` recusar `topo`, trocar por `centro` nos dois objetos.
