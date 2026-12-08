# Checagem do bloco 10 (Os navios do sul e o senhor de Owari)

## 2ª volta

**Veredito final: APROVADO**

Reconferi `bloco_10.json` contra as 9 correções da 1ª volta. Todas foram aplicadas.

| # | Correção | Aplicada? | Como ficou no bloco |
|---|---|---|---|
| 1 | Azuchi queimado "poucos anos depois" | Sim | "Depois da morte de Nobunaga, pegou fogo, cerca de uma semana depois, e não se sabe ao certo quem o incendiou. Hoje restam as bases de pedra." Confere com Wikipedia Azuchi. |
| 2 | Okehazama: destino de Quioto e morte no acampamento | Sim | "a tradição diz que o destino era Quioto. Alguns historiadores modernos duvidam desse objetivo." Ataque "durante uma tempestade"; "Yoshimoto foi morto no meio da confusão." |
| 3 | Azuchi "não precisava se esconder no alto de uma montanha" | Sim | "um poder que queria ser visto. Ficava numa colina à beira do lago, mas voltado para uma cidade que crescia aos seus pés." |
| 4 | Doce de ovos / "castelá" / tabaco | Sim | "um bolo macio, o pão de Castela, que dizem ter dado origem ao kasutera"; "Mais tarde, veio também o tabaco." |
| 5 | "mais armas que muita gente na Europa" | Sim | "há historiadores que dizem que, por volta do fim do século, era um dos países com mais armas do mundo." Está atribuído e sem comparação com a Europa. |
| 6 | "ninguém sabia direito de onde" | Sim | Trocado por "vistos como gente vinda de terras distantes". |
| 7 | "todos concordam" sobre os arcabuzes | Sim | "a maioria dos historiadores concorda". |
| 8 | Idade de Nobunaga | Sim | "quarenta e sete anos, ou quarenta e oito pela contagem japonesa da época". |
| 9 | Cena final inventada | Sim | "Imagine que estamos no templo... É uma cena que eu invento, só para fechar o capítulo." Está sinalizada na fala como imaginação. |

### Erros novos
Nenhum erro factual novo. Revi os trechos reescritos e o resto do bloco, e nada contradiz as fontes já listadas.

Ajuste opcional, não bloqueia a aprovação:
- Em Okehazama, "Os números variam nas fontes, mas todos concordam que a diferença era grande." O "todos" é absoluto. Sugestão: "mas as fontes concordam que...". É um ponto menor, porque a desproporção (cerca de 25 mil contra 2 a 3 mil, segundo Wikipedia Okehazama) não é contestada.

### Outros pontos
- Não há conselho de saúde, finanças ou direito, nem citação atribuída a pessoa real.
- Não há menção a ENEM, vestibular ou prova. O tom calmo é adequado ao nicho.
- O campo `"checado": false` no JSON é controle do pipeline e não foi alterado por mim. O bloco está liberado para ser marcado como checado.

---

# Checagem original (1ª volta)

**Veredito: REPROVADO** (3 correções obrigatórias; o resto são ajustes recomendados)

## Tabela

| Afirmação | Status | Fonte | Observação |
|---|---|---|---|
| Portugueses chamados de nanbanjin, "bárbaros do sul" | ✅ | Wikipedia Nanban; uso corrente | A explicação "ninguém sabia direito de onde" é especulação do roteiro (ver correção 6). |
| Tanegashima por volta de 1543, junco chinês, tempestade, portugueses a bordo | ✅ | Wikipedia Tanegashima (gun); Teppō-ki (1606) | "Por volta de" está correto: o ano é discutido. |
| Tokitaka comprou duas armas e mandou os ferreiros copiarem | ✅ | Teppō-ki, via Wikipedia | Já está com "segundo os relatos". |
| "Em poucas décadas, o país tinha mais armas de fogo do que muita gente na Europa" | ⚠️ | Wikipedia; Perrin (1979), tese debatida | Frase vaga e sem número. Ver correção 5. |
| Xavier em Kagoshima em 1549; cofundador dos jesuítas; Índia e sudeste asiático antes | ✅ | Britannica (Francis Xavier) | |
| Ficou "pouco mais de dois anos"; Quioto arruinada | ✅ | Britannica | Foi de agosto de 1549 a novembro de 1551. |
| Seda chinesa levada por portugueses, volta com prata japonesa | ✅ | Britannica (Sengoku) | |
| Tabaco, pão, doce de ovos que "deu origem ao castelá" / kasutera | ⚠️ | Wikipedia Castella | "Dizem" está bem. Mas kasutera é um bolo (pão de Castela), "castelá" não é termo usual em português e "doce de ovos" confunde. A data do tabaco é incerta (do fim do séc. XVI). Ver correção 4. |
| Nobunaga nasceu em 1534 em Owari, família de importância média | ✅ | Britannica (Oda Nobunaga) | |
| Juventude excêntrica, relato de crônicas posteriores | ✅ | Shinchō-kōki (Ōta Gyūichi) | Ressalva já presente. |
| Okehazama 1560, Imagawa Yoshimoto marchando rumo a Quioto, exército muito maior | 🔍 | Wikipedia Okehazama (25 mil contra 2 a 3 mil); parte da historiografia moderna discute o objetivo | Ver correção 2. |
| "Num dia de chuva forte... atacou o acampamento onde Yoshimoto descansava... morreu ali mesmo" | ⚠️ | Wikipedia Okehazama | A tempestade existiu, mas Yoshimoto saiu em fuga e foi morto perto do combate, não dentro do acampamento. Há também a controvérsia entre ataque pelo flanco e ataque frontal. |
| Aliança com Tokugawa Ieyasu (1561-62) | ✅ | Britannica | |
| Entrada em Quioto em 1568 apoiando candidato a xogum (Yoshiaki) | ✅ | Britannica | |
| Lutas contra monges guerreiros e seitas budistas armadas | ✅ | Britannica (Sengoku) | |
| Nagashino 1575, Nobunaga + Ieyasu contra Takeda, cercas de madeira, muitos arcabuzeiros, cavalaria detida | ✅ | Britannica (Nagashino); Wikipedia | |
| Fileiras de arcabuzeiros em revezamento, marcado como tradição e discutido | ✅ | Wikipedia Nagashino | Bem hedgeado. "Todos concordam" é um pouco forte (ver correção 7). |
| Interesse de Nobunaga em mapas e globos | ✅ | Relatos de Luís Fróis | |
| Azuchi: obra iniciada em 1576, lago Biwa, torre de vários andares, pinturas e ouro | ✅ | Wikipedia Azuchi (1576-1579; sete andares; Kanō Eitoku) | |
| Azuchi "foi queimado poucos anos depois" | ❌ | Wikipedia Azuchi | Pegou fogo cerca de uma semana depois de Honnō-ji. Ver correção 1. |
| Azuchi como poder que "não precisava se esconder no alto de uma montanha" | ⚠️ | Wikipedia Azuchi | O castelo ficava no alto de uma colina (Azuchi-yama, cerca de 100 m). Ver correção 3. |
| Rakuichi-rakuza, fim de guildas e redução de pedágios | ✅ | Wikipedia Rakuichi-rakuza | A política é anterior a Nobunaga e ele a aplicou em cidades específicas. O roteiro já diz "algumas cidades", o que basta. |
| Honnō-ji em 1582, poucos homens, Akechi Mitsuhide, motivo incerto | ✅ | Wikipedia Honnō-ji Incident (cerca de 150 homens contra 13 mil, 21/06/1582) | |
| "Nobunaga morreu quando tinha quarenta e oito anos" | ⚠️ | Wikipedia Oda Nobunaga (nasc. 1534, morte em 21/06/1582) | Pela contagem ocidental, tinha 47. Os 48 vêm da contagem japonesa tradicional. Ver correção 8. |
| Hideyoshi longe, cercando um castelo, sem saber ainda | ✅ | Wikipedia Honnō-ji Incident | Cercava Takamatsu e soube no dia seguinte. |
| Cena final (mulher na loja de chá, sinos) | ⚠️ | Imaginação | Cena inventada, apresentada como fato. Ver correção 9. |

## Correções exatas

1. **Trecho:** "O castelo não durou muito, foi queimado poucos anos depois, e hoje restam as bases de pedra."
   **Correção:** "O castelo não durou muito. Depois da morte de Nobunaga, pegou fogo, cerca de uma semana depois, e não se sabe ao certo quem o incendiou. Hoje restam as bases de pedra." A obra durou de 1576 a 1579, então ele ficou de pé por pouco tempo, e "poucos anos" está errado.

2. **Trecho:** "Um poderoso senhor vizinho, Imagawa Yoshimoto, marchou com um exército muito maior rumo a Quioto, e precisava atravessar as terras de Nobunaga."
   **Correção:** "...marchou com um exército muito maior, e a tradição diz que o destino era Quioto. Alguns historiadores modernos duvidam desse objetivo." Trocar também "atacou o acampamento onde Yoshimoto descansava, e venceu. O poderoso senhor morreu ali mesmo" por "atacou as tropas de Yoshimoto durante uma tempestade, e venceu. Yoshimoto foi morto no meio da confusão." Isso evita a versão de que ele morreu dentro do acampamento, e a forma exata do ataque (flanco ou frontal) é discutida.

3. **Trecho:** "um símbolo de uma ideia nova, a de um poder que não precisava se esconder no alto de uma montanha. Podia ficar à vista, junto de uma cidade"
   **Correção:** O castelo ficava numa colina. Reescrever: "...a de um poder que queria ser visto. Ficava numa colina à beira do lago, mas voltado para uma cidade que crescia aos seus pés, e feito para impressionar quem passava."

4. **Trecho:** "o tabaco, o pão e um doce de ovos que, dizem, deu origem ao castelá, que ainda existe no Japão com o nome de kasutera"
   **Correção:** "o tabaco, o pão e um bolo macio, o pão de Castela, que dizem ter dado origem ao kasutera, que ainda existe no Japão." Se quiser manter o tabaco, trocar por "e, mais tarde, o tabaco", porque a chegada é incerta e posterior.

5. **Trecho:** "Em poucas décadas, o país tinha mais armas de fogo do que muita gente na Europa."
   **Correção:** "Em poucas décadas, o Japão passou a ter um número enorme de armas de fogo, e há historiadores que dizem que, por volta do fim do século, era um dos países com mais armas do mundo." Tirar "muita gente na Europa", que não tem base clara.

6. **Trecho:** "e que ninguém sabia direito de onde."
   **Correção:** Remover ou trocar por "e que eram vistos como gente vinda de terras distantes". É especulação, e a explicação sobre os "bárbaros do sul" ficou mais forte do que as fontes permitem.

7. **Trecho:** "Mas todos concordam que os arcabuzes tiveram um papel grande"
   **Correção:** "Mas a maioria dos historiadores concorda..." (recomendado, porque "todos" é absoluto).

8. **Trecho:** "Nobunaga morreu ali, quando tinha quarenta e oito anos."
   **Correção:** "quando tinha quarenta e sete anos", ou "quarenta e sete, ou quarenta e oito pela contagem japonesa da época". Ele nasceu em 1534 e morreu em 21/06/1582.

9. **Trecho:** "Por ora, fiquemos no templo de Honnō-ji, na manhã seguinte. A fumaça sobe devagar [...] uma mulher abre as portas de uma loja de chá..."
   **Correção:** Sinalizar na fala que é imaginação: "Imagine que estamos no templo de Honnō-ji, na manhã seguinte. É uma cena que eu invento, só para fechar o capítulo. A fumaça sobe devagar [...]". Assim a cena inventada não passa por fato histórico.

## Observações sem necessidade de correção
- A tradução "bárbaros do sul" e a data aproximada de 1543 estão com a cautela necessária.
- Não há conselho de saúde, finanças ou direito, nem citação atribuída a pessoa real.
- O poema do passarinho não aparece neste bloco, e portanto não há o que checar aqui.
- Itens que ainda precisam de checagem em blocos posteriores: ordem de datas de Nagashino e Azuchi, se forem repetidas.
- Escopo do nicho: sem menções a ENEM, vestibular ou prova. Tom calmo adequado.
