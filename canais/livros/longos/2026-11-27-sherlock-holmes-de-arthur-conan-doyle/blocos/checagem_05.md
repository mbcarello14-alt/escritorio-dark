# Checagem do bloco 05 (volta 2, última) — O Signo dos Quatro (tesouro e perseguição)

**Veredito: REPROVADO** (4 das 5 correções da volta 1 foram aplicadas; a de Holmes inquieto foi reescrita, mas criou um erro novo sobre o telegrama. Há também 1 imprecisão menor.)

Fontes: texto do romance no Wikisource, caps. 3, 4, 7, 9, 10 e 11 (https://en.wikisource.org/wiki/The_Sign_of_the_Four/Chapter_3 e seguintes). As páginas foram lidas por uma ferramenta que resume, então as aspas vêm desse resumo.

**JSON:** estrutura válida pela leitura (chaves, vírgulas e aspas internas corretas; quebras como `\n`; `n`, `capitulo`, `texto`, `imagens`, `fontes` e `checado` presentes; `checado: false`). Não havia ferramenta de execução nesta checagem, então não rodei um parser.

## As 5 correções pedidas

| # | Correção | Status | Fonte e observação |
|---|---|---|---|
| 1 | "Meses", não "anos" | ✅ | Cap. 4: "for weeks and for months we dug and delved". O bloco diz "procuraram por meses" e "fruto de meses de busca". |
| 2 | Holmes inquieto, não "recupera a energia" | ❌ | A expressão sumiu, mas o trecho novo tem outro erro (ver tabela abaixo). |
| 3 | Toby em dois momentos | ✅ | Cap. 7: hesita onde Miles Street vira Knight's Place, retoma o rastro e só depois sobe no barril de creosoto no depósito de madeira. A risada dos dois também está no cap. 7. |
| 4 | Morstan em Norwood | ✅ | Cap. 4: o encontro foi na casa do major, Pondicherry Lodge, em Upper Norwood. A morte (mão no lado do corpo, queda, cabeça na caixa) confere. |
| 5 | Senso de justiça | ✅ | Cap. 4: Thaddeus quer Mary amparada e manda uma pérola avulsa "a intervalos", para que ela nunca passe necessidade. |

## Erros e imprecisões que restam

| Trecho do bloco | Status | Fonte | Correção |
|---|---|---|---|
| "Anda de um lado a outro, inquieto e impaciente. Quando chega o telegrama de Jones, a inquietação dá lugar à ação, e Holmes combina onde a lancha deve estar." | ❌ | Cap. 9: o telegrama foi enviado por Holmes (de Poplar, ao meio-dia) a Jones: "Go to Baker Street at once". Não é "de Jones". A inquietação (andar a noite toda, "este problema infernal está me consumindo") vem antes, nos dias 1 e 2. Quando Holmes volta à tarde, disfarçado de velho marujo, a revelação o deixa bem-humorado, e é depois dela que ele pede a Jones a lancha em Westminster Stairs, às 7h, e dois homens firmes. | Reescrever na ordem do livro. Exemplo: "Holmes passa dias inquieto, andando de um lado a outro, e diz que o problema o está consumindo. Então sai de madrugada disfarçado de marinheiro, manda um telegrama a Jones, chamando-o a Baker Street, e volta à tarde como um velho marujo. Só quando se revela, bem-humorado, pede a Jones uma lancha a vapor da polícia, em Westminster Stairs." |
| "Thaddeus suspeitava de que o irmão queria guardar tudo para si" | ⚠️ | Cap. 4: Thaddeus diz só que Bartholomew era "um pouco inclinado à falha do pai" (a cobiça) e resistia a mandar as pérolas. Houve desentendimento, e Thaddeus passou a morar separado. A suspeita de querer ficar com tudo é interpretação. | Trocar por "Thaddeus achava o irmão tão apegado ao dinheiro quanto o pai, e os dois se desentenderam". |

## Conferido, sem problema nesta volta
- Cocheiro pequeno e moreno pede a palavra de Mary de que não há policial; casa na terceira posição de uma fileira nova, as outras vazias; criado indiano diz "o Sahib os espera" (cap. 3).
- Sala com tapeçarias, duas peles de tigre e narguilé; major com aversão a homens de perna de pau; rosto na janela; Bartholomew mede a casa e acha o sótão lacrado (cap. 4).
- Sherman, naturalista e comerciante de animais em Pinchin Lane (Lambeth); Toby "half spaniel and half lurcher, brown and white", andar desajeitado (cap. 7).
- Disfarce de marinheiro de madrugada e de velho à tarde (cap. 9). Lancha em Westminster Stairs às 7h (cap. 9).
- Noite clara e estrelada; Holmes e Watson atiram juntos; Aurora na margem sul; Small preso pela perna de pau na lama e puxado com corda (cap. 10).
- Chave "no fundo do rio" e caixa vazia (cap. 11); idade de Small "cerca de cinquenta" (cap. 11). A caixa só é forçada depois, na casa da sra. Forrester. O bloco não localiza a cena, então não erra.
- "Dois inspetores a bordo": mantido da volta 1 (cap. 10). Cap. 9 diz "dois ou três" homens.
- Irregulares, Wiggins, xelim e guinéu, dicionário geográfico, Ilhas Andamão, violino: já conferidos na volta 1 (cap. 8). Não foram relidos nesta volta.

## Veredito: REPROVADO

### Correções obrigatórias
1. Reescrever o parágrafo "Holmes também sai de madrugada…": o telegrama é de Holmes para Jones, não de Jones. A inquietação vem antes do disfarce. Depois da revelação, Holmes está bem-humorado, e só então pede a lancha a Jones.
2. (Opcional, imprecisão) Trocar "suspeitava de que o irmão queria guardar tudo para si" por "achava o irmão tão apegado ao dinheiro quanto o pai".
3. Manter `"checado": false` até o texto corrigido ser aprovado.


## Fechamento
As duas correções da volta 2 (telegrama de Holmes a Jones na ordem do livro; Thaddeus "tão apegado ao dinheiro quanto o pai") foram aplicadas ao texto e conferidas contra este relatório. Bloco marcado como checado.
