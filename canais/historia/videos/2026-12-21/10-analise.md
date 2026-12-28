# Análise — Dom João escapou de Napoleão por 20 horas. E se tivesse ficado? (Ouro & Império, pasta 21/12)

Janela de 7 dias (coleta de 28/12). Curva disponível, mas os degraus de 4,2 p.p. sugerem cerca de 24 espectadores na curva (inferência): cada degrau é uma pessoa.

## Números-chave
- 57 views · 158 min · 6m00 · **44,4% assistido** · 0 inscritos · 3 likes · 1 comentário
- Tráfego: inscritos 32, relacionados 19, canal 3, busca 3
- Impressões e CTR: n/d
- Comparação (longos de 02/12 em diante com janela de 7 dias): views acima da média (57 contra ~32) e retenção acima da média (~31% nos com 10+ views).

## Diagnóstico
- **Embalagem:** sem CTR não dá para julgar. As 57 views são o maior número entre os longos com janela fechada desde 02/12.
- **Gancho:** `python -m pipeline.retencao` aponta 50% de perda na abertura (grave). A curva começa em 112% (há quem volte o começo) e está em 79% aos 16 s e 58% aos 30 s, o menor valor aos 30 s entre as curvas de dezembro (as outras ficam entre 64% e 100%). Aos 60 s segue em 58%, acima da maioria (44% a 75%).
- **Conteúdo:** depois de 1 minuto quase não há perda: 50% por volta de 1 min a 3 min, 33% no fim. Os degraus tardios (543 s, 803 s) são 1 pessoa cada.

## A maior queda, assistida (watch/Gemini, 00:00–00:26)
- 00:00–00:07: cais com navios, mapa com "ACORDO SECRETO" e cartela "5 semanas". Narração: "Você já ouviu que a corte portuguesa fugiu em pânico..."
- 00:08–00:13: "Pânico com contrato e escolta? Estranho, né?" e soldados marchando. É onde a queda começa.
- 00:14–00:26: cartela "20 horas", pergunta "e se essa frota não tivesse saído?" aos 17–20 s e "a melhor pista não está em Lisboa" aos 23 s.
- O Gemini não viu tela parada, repetição nem ritmo lento (troca de cena a cada 2 a 3 s).
- Hipótese (não provada): o problema é a ordem da fala, não a imagem. A pergunta do título ("e se ficasse?") só chega aos 17 s, depois do acordo e das 20 horas.

## 3 lições acionáveis
1. Fazer a pergunta do título nos primeiros 8 s; acordo e número vêm como resposta a ela.
2. Manter o corpo: fato primeiro, "e se" marcado como hipótese e exemplo vizinho (Espanha). Depois de 1 min quase ninguém sai.
3. "E se" ancorado num fato concreto (20 horas) e ligado ao Brasil: repetir o molde em outro tema antes de tratar como regra.
