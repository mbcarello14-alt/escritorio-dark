# Checagem do bloco 13 (O Grande Gatsby, o passado que ele quer repetir) — 2a rodada

Veredito: APROVADO

Fontes: texto integral no Project Gutenberg (https://gutenberg.org/ebooks/64317, cap. 4 a 8, conferido na fonte nesta rodada), Britannica (resumo do livro e Lei Seca) e a checagem da 1a rodada (Wolfsheim/Rothstein/Black Sox).

## Os pontos pedidos, conferidos no texto do Gutenberg

| Afirmação do bloco | Status | Fonte | Observação |
|---|---|---|---|
| Cody deixou "vinte e cinco mil dólares" a Gatsby | Confere | Cap. 6: "a legacy of twenty-five thousand dollars" | Nenhuma |
| A herança nunca chegou a Gatsby | Confere | Cap. 6: "He didn't get it" | Nenhuma |
| Ella Kaye ficou com tudo | Confere | Cap. 6: "what remained of the millions went intact to Ella Kaye" | Nenhuma |
| "por um truque dos advogados" | Impreciso (leve) | Cap. 6: "the legal device that was used against him"; o livro não diz "advogados" | Tolerável como paráfrase de "artifício legal". Se quiser fidelidade total: "por um artifício legal". Não bloqueia |
| Nick diz que Gatsby a conquistou "sob falsos pretextos" | Confere | Cap. 8: "he had certainly taken her under false pretences" (é Nick narrando) e "he let her believe that he was a person from much the same strata as herself" | Nenhuma |
| Relógio parado na lareira, cabeça de Gatsby quase o derruba, ele segura a tempo | Confere | Cap. 5: "a defunct mantelpiece clock", que tomba e Gatsby segura | Nenhuma |
| Leitura simbólica do relógio ("essa leitura é nossa, não de Nick") | Confere | Interpretação, agora assumida como do narrador do vídeo | Nenhuma |
| Terno de flanela branca, camisa prateada e gravata dourada | Confere | Cap. 5: "a white flannel suit, silver shirt, and gold-coloured tie" | Nenhuma |
| Colar de pérolas de trezentos e cinquenta mil dólares | Confere | Cap. 4: "a string of pearls valued at three hundred and fifty thousand dollars" | Nenhuma |
| Wolfsheim: nariz expressivo, olhinhos miúdos, abotoaduras de molares humanos | Confere | Cap. 4 | Corrigido da 1a rodada |
| Wolfsheim e a World Series de 1919 "segundo Gatsby"; Rothstein só como suspeita | Confere | Cap. 4: "the man who fixed the World's Series back in 1919"; Rothstein tratado como suspeita não provada | Redação cuidadosa, sem difamar pessoa real |
| Oxford: cinco meses, duvidado por Tom e Jordan | Confere | Cap. 3/4/7 | Nenhuma |
| Daisy: "amou Tom uma vez, mas também amou Gatsby" | Confere | Cap. 7: "I did love him once—but I loved you too" | Nenhuma |
| Gatsby e Daisy voltam no carro amarelo, Daisy dirigindo | Confere | Cap. 7 (Tom manda ir "in Mr. Gatsby's car"; depois Gatsby admite que Daisy dirigia) | Nenhuma |
| "Nick fica chocado" com a ideia de brincar com a fé de cinquenta milhões | Confere | Cap. 4 | Corrigido da 1a rodada |
| Demais itens (infância, Louisville, casamento, farmácias, Lei Seca, chá, camisas, festa, aniversário, Wilson, Plaza) | Confere | Itens já aprovados na 1a rodada, sem alteração de conteúdo | Nenhuma |

## Tamanho e formato

- Limite do formato (`pipeline/config/livros.yaml` e `pipeline/longo.py`): alvo de 1250 palavras por bloco, aceito de 937 a 1625 (0,75x a 1,3x).
- Contagem feita à mão, por parágrafo (não tenho como rodar `wc` aqui): cerca de 1.400 palavras. Fica abaixo do teto de 1625, mas cerca de 12% acima do alvo de 1250. Passa na validação; se quiser ficar mais perto do alvo, o parágrafo da cidade e do Plaza aceita corte, mas não é obrigatório.
- Números por extenso: não há algarismos no texto falado. OK.
- 4 descrições em `imagens`: OK.
- Falta `"checado": true` no JSON; é o orquestrador que marca depois deste veredito (não editei o bloco).
- Recomendo rodar `python -m pipeline.longo validar <pasta>` para confirmar a contagem exata.

## Nicho e outros riscos

- Todo o conteúdo é sobre o livro (Marca-Página), sem virar aula de história.
- Sem conselho de saúde, finanças ou direito. Nada difamatório: Rothstein aparece só como "dizem", marcado como não provado.
- Sem citação de pessoa real não confirmável.

## Resultado

APROVADO. Todas as correções obrigatórias da 1a rodada foram aplicadas. Uma sugestão opcional: trocar "truque dos advogados" por "artifício legal".
