# Checagem do bloco 9 (volta 2 de 2) — O Carbúnculo Azul e o balanço do livro

**VEREDITO: APROVADO**

Fontes: Wikisource (texto do conto), Wikipedia (The Adventure of the Blue Carbuncle; The Adventures of Sherlock Holmes), `plano.json` e o relatório da volta 1. As fontes usadas são as mesmas da volta 1; a conferência foi feita contra o enredo e as passagens já levantadas nela.

## JSON
Não há ferramenta Bash nesta sessão, então não rodei `python3 -c json.load`. Fiz a inspeção manual do arquivo. As chaves `n`, `capitulo`, `texto`, `imagens` (4), `fontes` (4) e `checado` estão presentes. Aspas e vírgulas estão fechadas, e as quebras de linha dentro de `texto` aparecem como `\n`. Não vi erro de sintaxe. Recomendo rodar o `json.load` no pipeline, por segurança. `checado` continua `false`, e quem muda isso é o fluxo, não o bloco.

## As 7 correções da volta 1 foram aplicadas?

| # | Correção | Situação |
|---|---|---|
| 1 | "segunda manhã depois do Natal", "madrugada do dia de Natal", briga com arruaceiros, chapéu derrubado, homem foge quando Peterson se aproxima, "conhecido" | Aplicada, com o texto exato |
| 2 | Dedução do chapéu antes da pedra ("Antes de a pedra aparecer...", "Naquela manhã, Holmes examinou...") | Aplicada |
| 3 | Pedra "do tamanho de um feijão" | Aplicada |
| 4 | Baker fala do clube de gansos. Holmes vai ao bar e o dono indica o comerciante | Aplicada |
| 5 | Comerciante irritado, outro homem chega enquanto Holmes está lá, "com uma aposta", "esse homem aflito" | Aplicada |
| 6 | Ryder foi à casa da irmã, escondeu a pedra na goela de um ganso, a irmã já tinha mandado as aves, ele levou outro ganso, a ave certa foi para a mesa de Peterson | Aplicada |
| 7 | Final com a campainha, "por uma noite", Strand "um conto por mês" sem causa inventada, "Só em três deles", "várias das mulheres", "já vinha de Um Estudo em Vermelho", "doze noites calmas", "Doyle escreveu mais doze contos... a partir de dezembro de 1892" | Aplicada |

## Erros novos?
Reli o texto inteiro contra o conto e não achei erro novo.

- Baker recusa as penas, as pernas e o papo do primeiro ganso e fica com o ganso novo. Por isso "não pede nem as entranhas do primeiro" está correto como paráfrase. Holmes tira daí a conclusão de que Baker não sabia da joia.
- O trecho "Ryder acabou levando outro ganso, sem pedra" bate com a confissão de Ryder.
- O caso contra Horner "deve cair" é inferência prudente, e o texto não afirma a soltura.
- A Strand publicou o conto de janeiro de 1892, o livro saiu em outubro de 1892, e os contos de *Memórias* começam em dezembro de 1892. Tudo bate com a Wikipedia.
- Leeds e Cheltenham estão atribuídos à Wikipédia. A lista de 1927 (1º Banda Malhada, 2º Liga dos Ruivos, 5º Escândalo na Boêmia) confere.
- O trecho sobre A Banda Malhada, as mulheres e a Inglaterra de classes está marcado como "observação do canal". É opinião declarada, não fato.
- Spoiler avisado, dentro do nicho, sem conselho de saúde, finanças ou direito, sem citação inventada e sem difamação.

## Observação menor (não bloqueia)
"Frio lá fora, fogo aceso" é ambientação que o texto consultado não confirma literalmente. É plausível para uma cena de inverno com lareira, e o risco é baixo. Se quiser blindar, use "num inverno londrino".
