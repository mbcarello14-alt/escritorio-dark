# Storyboard: O Pequeno Príncipe (Marca-Página, 2026-12-02)

Sem desenhos originais do livro nem capas. Todas as ilustrações de IA têm `movimento` e um elemento vivo (partículas, neblina ou luzes).

## 1. O presente embrulhado (11 cenas, gancho em cortes de 2 a 5 s)
1. cena_animada: criança ganha o livro na sala de Natal
2. ilustracao: dedicatória a um adulto
3. cena_animada: homem com fome e frio em Paris
4. mapa_animado: França ocupada
5. ilustracao: aviador diante de um ponto de interrogação
6. cena_animada: aviador no deserto, miragem
7. mapa_animado: Mediterrâneo, 1944 (título inferior Saint-Exupéry)
8. citacao: a frase da raposa
9. ilustracao: tradutor com a palavra
10. ilustracao: desembrulhando o presente
11. ilustracao: chamada de engajamento (laço dourado)

## 2. Aviso e ficha num bilhete (7)
Caneca e camiseta, botão de pausa, cartão da ficha, mapa Nova York 1943, linha do tempo (Brasil anos 1950), cena_animada de Dom Marcos Barbosa, leitura de tarde.

## 3. Um livro nascido no exílio (12)
Cena do aeródromo, mapa da Líbia, dois aviadores no deserto, aviador sozinho, mapa atlântico (exílio), Elizabeth Reynal, dedicatória, Léon Werth, Werth com fome e frio, o menino que ele foi, linha do tempo (França 1945-46), críticos.

## 4. Livro de criança? E os adultos de papelão (12)
Crítico e criança, comparação de vendas, contador de 328 mil avaliações, aviador e menino, asteroide, viagem pelos asteroides, seis adultos, empresário, adultos de papelão, palco de teatro, homem deixando brinquedos, rosa e raposa.

## 5. A rosa, a raposa e o verbo do tradutor (12)
Rosa vaidosa, jardim de rosas, raposa e menino, essencial invisível, citação, pegadinha, raposa arisca, Ferreira Gullar, comparação cativar x domesticar, calendário (para sempre), chamada de engajamento (raposa), cartões de frases.

## 6. Frases que não são do livro (10)
Fábrica de frases, casal olhando o horizonte, cartão Terra dos Homens, navio, linha do tempo (Cidadela), escultor, engenheiro com projeto de avião, caixa de correio, balança, deserto escuro.

## 7. O final que não cabe no cartão (11)
Cartão de spoiler, serpente, aviador assiste, pegadas na areia, presente com cobra, Silvia Hamilton, museu Morgan, mapa 31/07/1944, pescador e pulseira (1998), deserto e mar, rosa sob cúpula rachada.

## 8. A rosa sem voz (8)
Rosa sem fala, moeda de um lado só, Consuelo, jardim de rosas e casal, linha do tempo (Mémoires de la rose), lupa na rosa, livro dando lição na colher, cartão na estante.

## 9. Por que a gente dá, e o veredito (9)
Estante de edições, lista de edições, livrinho e cartão gigante, temas do livro, planeta quintal, leitora satisfeita, pai e criança assustada, chamada final, próximo livro (A Revolução dos Bichos).

## Pontos de atenção
- Mapas com `camera_para` em bbox e `cena_animada` com figurinos fora do exemplo (`cientista`, `monge`) precisam passar no `pipeline.validar`.
- Cartões, comparações, listas e citações somam cerca de 10 cenas de aproximadamente 100.
- Nenhum `sintetico_realista` necessário (tudo em estilo cartum). A cena do pescador e a de Saint-Exupéry são genéricas, sem rosto real.
- Fatos do bloco 7 (rota do voo em 1944) não foram traçados no mapa; só o destaque da data.
