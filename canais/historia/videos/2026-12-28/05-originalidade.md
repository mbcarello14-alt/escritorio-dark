# Originalidade: Titanic, havia um navio perto. Por que ele não foi?

**Semáforo: 🟡 ajustar**

O conteúdo se sustenta. O problema é a embalagem e algumas fórmulas, que repetem o vídeo de Pompeia (25/12), três dias antes.

Comparado com os roteiros de 18/12 (Natal), 21/12 (Dom João), 23/12 (URSS), 25/12 (Pompeia) e 26/12 (Paraguai, só o começo lido). O `historico.md` para em 13/12, por isso a comparação foi feita nos roteiros.

## Notas
| Item | Nota | Motivo |
|---|---|---|
| 1. Variação | 6 | As duas pontes alternadas e os fones como fio são estrutura própria. Mas o título, o fecho e a pergunta ao espectador seguem o molde de Pompeia. |
| 2. Valor próprio | 8 | Junta a noite, os julgamentos de 1912 e a revisão de 1992, separa o que é certo do que é disputa e toma posição ("você tenta salvar antes de saber se vai conseguir"). |
| 3. Voz humana | 6 | Oral e concreta, com tiques repetidos. `nota_miguel` está vazia: a tese e a opinião são do narrador, não do Miguel. |
| 4. Conteúdo reutilizado | 9 | O dossiê prevê fotos em domínio público e ilustração própria, sem cenas de filmes. O storyboard ainda não existe. |
| 5. Temas sensíveis | 10 | Não há especialista dando conselho. O juízo sobre Lord está marcado como opinião e o texto dá o outro lado. |

**Onde repete Pompeia**
- Título: "havia horas para fugir. Por que tantos ficaram?" e "havia um navio perto. Por que ele não foi?".
- Fecho: "Então, por que...?", lista de motivos, "a minha opinião é esta".
- Meio: "Agora é com você. Teto ou rua?" e "Você é o Stone".
- O bloco 11 ainda cita o título de Pompeia e deixa o par à mostra.

## As 3 mudanças de maior impacto
Nenhuma aumenta o texto. Aplicar em `03-roteiro.md` e `roteiro.json`.

### 1. Separar de Pompeia no título e na chamada final
- `titulo_provisorio` (e referência para o SEO): **"Titanic: o navio que viu os foguetes e ficou parado"**.
- Bloco 11, trocar de "E, se quer outra tragédia" até o fim por: "E tem o vídeo de Pompeia aqui no canal, com o homem que saiu com uma tigela na cabeça."

### 2. Tirar a fórmula do fecho (bloco 11)
- "Então, por que o navio perto não foi? Porque o rádio dormia. Porque quem viu os foguetes desconfiou, mas desconfiou baixinho. E porque o capitão" por: "Três coisas seguraram aquele navio. O rádio dormia. Quem viu os foguetes desconfiou baixinho. E o capitão"
- "Só que a minha opinião é esta: ele não precisava ter certeza." por: "Mesmo assim, certeza ele não precisava ter."
- "Porque todo mundo já viu um foguete no horizonte e pensou:" por: "Porque dá pra se imaginar ali, olhando a luz e pensando:"

### 3. Limpar os tiques e acertar as chamadas
| Bloco | Está | Trocar por |
|---|---|---|
| 1 | "Repara nisso: cerca de" | "Cerca de" |
| 2 | "Guarda isso, porque o homem" | "Ou seja: o homem" |
| 3 | "Segura essa briga, porque ela atravessa" | "Essa briga atravessa" |
| 4 | "Agora presta atenção na ordem das coisas, porque pra mim o vídeo inteiro mora aqui." | "E a ordem das coisas importa." |
| 7 | "Aqui não tem graça nenhuma pra fazer." | cortar |
| 8 | "E agora vem a parte que quase ninguém conta." | cortar |
| 9 | "Repara nesse talvez. Ele costuma sumir" | "Esse talvez costuma sumir" |
| 10 | "Mas repara no que não mudou." | "E uma coisa não mudou." |

A regra do canal pede inscrição, like e comentário no começo, no meio e no fim. Falta comentário no bloco 1 e inscrição no bloco 6.
- Bloco 1, trocar de "Se você gosta de história" até o fim por: "Já se inscreve, deixa o like e conta nos comentários o que você sabia sobre esse navio."
- Bloco 6, trocar "E deixa o like, se essa dúvida te pegou. Porque a noite do Stone ainda não acabou." por: "E se essa dúvida te pegou, deixa o like e se inscreve."

## Para o diretor visual
- Nada de imagens dos filmes de 1958 e 1997, nem de clipes de outros canais.
- Redesenhar o mapa do MAIB e recriar os depoimentos como fichas, sem capturar sites.
- Lord, Rostron e os demais em estilo pintura. Se alguma imagem de pessoa real sair realista, marcar `sintetico_realista: true`.

## Pergunta para o Miguel
**Quem você culpa mais: o capitão Lord, que não transformou a dúvida em ordem, ou o oficial Stone, que conhecia a regra dos foguetes e não desceu para acordá-lo? Por quê?**

A resposta entra no bloco 11, no lugar do parágrafo de opinião, sem alongar o texto. Sem resposta, fica a opinião atual do narrador, que não deve ser apresentada como do Miguel. A revisão de 1992 também aponta a falha de Stone (MAIB p. 16–17, dossiê item 31), caso a resposta vá por aí.
