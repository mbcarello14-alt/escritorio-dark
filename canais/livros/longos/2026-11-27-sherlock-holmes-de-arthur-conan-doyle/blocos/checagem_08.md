# Checagem do bloco 8 (volta 2) — A Liga dos Ruivos e A Banda Malhada

**Veredito: APROVADO**

As 9 correções da volta 1 foram aplicadas e conferem com o texto dos contos. Não apareceu erro factual novo. Há 2 observações de clareza, que não bloqueiam.

## Método e limites
- Fontes: texto integral da edição Standard Ebooks de *As Aventuras de Sherlock Holmes* (mesmo texto de domínio público do Gutenberg e da Wikisource), lido por ferramenta de extração. Citações abaixo são trechos curtos. As páginas da Wikisource citadas em `fontes` não foram reabertas, porque na volta 1 só traziam metadados.
- JSON: o ambiente desta volta não tem Bash, então `json.load` não foi executado. Li o arquivo inteiro. As chaves `n`, `capitulo`, `texto`, `imagens`, `fontes` e `checado` estão presentes. Aspas, vírgulas e colchetes estão fechados, e as quebras de linha dentro de `texto` estão escapadas como `\n\n`. Não vi nada que quebre o parse. Se o pipeline tiver validador, ele confirma isso.
- `checado` continua `false`, que é o estado esperado antes da liberação.

## Conferência das 9 correções

| # | Correção pedida | Aplicada? | Confere com o conto? |
|---|---|---|---|
| 1 | Sem "reconhece John Clay" antes do cofre | Sim: "Holmes responde que já imaginava, pois conhece a fama de um criminoso assim, ousado e frio" | ✅ Holmes diz "I thought as much" e confirma as orelhas furadas |
| 2 | "Naquela mesma noite" | Sim | ✅ Holmes: "Today being Saturday... I shall want your help tonight" |
| 3 | Presidente do conselho de diretores | Sim | ✅ "chairman of directors" |
| 4 | Archie escapa, ponta do casaco, homens na porta | Sim | ✅ Clay: "I see you have got his coattails". Holmes: "three men waiting for him at the door". A captura não é narrada, e o bloco não a afirma |
| 5 | "de família arruinada" no lugar de "endividado" | Sim | ✅ A casa está sob hipoteca pesada e as terras foram vendidas |
| 6 | "Na noite passada" | Sim | ✅ Helen: "when last night, as I lay awake" |
| 7 | Ordem luz, cheiro, som; fósforo; silêncio absoluto | Sim | ✅ Luz na direção do ventilador, depois "burning oil and heated metal", depois som "like a small jet of steam". Holmes "struck a match, and lashed... with his cane" |
| 8 | "a mais mortal da Índia" | Sim | ✅ "the deadliest snake in India" |
| 9 | Final reescrito, sem a invenção sobre poupar Helen | Sim | ✅ Ver abaixo |

Detalhe do item 9: a invenção "não conta aos policiais" foi removida. O bloco agora diz "Conclui-se que Roylott morreu por brincar imprudentemente com um bicho perigoso", e o conto traz "indiscreetly playing with a dangerous pet". A frase "Holmes admite a Watson que é, de forma indireta, responsável" confere com "indirectly responsible". A frase "isso não vai pesar muito na consciência dele" confere com o texto, em que Holmes diz que isso não pesará muito. "Helen... vai viver com uma tia" confere com "her good aunt at Harrow".

## Reconferência do restante do bloco

- Datas e números conferem: Strand em agosto de 1891 e fevereiro de 1892, abril de 1883, quatro horas por dia durante oito semanas, e a espera de pouco mais de uma hora (Watson conta uma hora e um quarto).
- A lista de favoritas de Doyle em 1927 (Banda Malhada em primeiro, Liga dos Ruivos em segundo) foi confirmada na volta 1 pela Wikipedia e não mudou.
- A frase "ele a chamava de volta com o leite e com o assobio" está precedida por "Holmes explica que", como sugerido na volta 1. Isso a deixa como teoria de Holmes dentro do conto. O texto cita o leite ("probably by the use of the milk... to return to him when summoned").
- Quartos: Holmes e Watson esperam no quarto onde Julia morreu e onde Helen dormia, e Helen vai para o quarto antigo dela. O bloco diz "Helen dormirá em outro quarto, e ele e Watson ocuparão o dela". Está correto.
- O cofre, a corda falsa, a cama parafusada, a ventilação e o pires de leite conferem.
- Nicho: o bloco fala do livro, sem virar aula, e traz o aviso de spoiler. Não há menção a ENEM nem a prova. Sem afirmação de saúde, finanças ou direito, e sem difamação de pessoa real. Todos os personagens são ficcionais.

## Observações (não bloqueiam)

1. O nome "Clay" aparece na cena do cofre ("Clay sobe", "A polícia prende Clay") sem apresentação, depois que a correção 1 tirou a menção ao nome. Para quem só ouve, uma frase curta ajudaria, por exemplo "Sobe John Clay, o falso assistente". O conto o nomeia nesse ponto. O mesmo vale para "um cúmplice ruivo, que se chama Archie", que é o falso Duncan Ross da Liga. Isso é opcional, porque o trecho já se entende.
2. Herdado da volta 1: o `plano.json` intitula o capítulo 8 como "a Liga dos Cabeludos Ruivos". O nome correto é Liga dos Ruivos. Corrija isso no plano, na descrição e nos capítulos.
