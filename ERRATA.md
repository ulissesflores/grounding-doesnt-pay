# Errata

## 2026-12-22 — version 0.1.0 (sealed run `20260719T201522Z`)

**English.** The domain-blind filter of the registered scoring (`code/score_pilot.py`) compared accented words against an unaccented stop list: the seed word "biomimetico" was removed from the ideas, "biomimético" was not (about 80 occurrences escaped). The frozen scores, the paper and the README were derived with that filter and are left as published. The same 180 frozen records re-scored with accent folding (`code/pilot_config_accentfold.json`, outputs in `data/amendment-2026-12-22/`) give:

| | registered scoring | accent-folded |
|---|---:|---:|
| Clusters, agglomerative, C1 / C2 / C7 (English encoder) | 99 / 145 / 161 | 99 / 149 / 166 |
| Clusters, HDBSCAN, C1 / C2 / C7 | 11 / 2 / 9 | 11 / 2 / 13 |
| Clusters per 1k input tokens, agglomerative, C2 / C7 | 7.601 / 1.263 | 7.811 / 1.302 |
| C7 over C1, clusters ratio (paper: "1.63x") | 1.63x | 1.68x |
| Caching floor of C7, read price 0.10x / 0.16x | 5.425 / 4.448 | 5.594 / 4.586 |
| Reuses for C7 to overtake C1 at 0.10x (English encoder) | about 137 | about 67 |
| Multilingual encoder, clusters C1 / C2 / C7 | 66 / 109 / 141 | 64 / 109 / 150 |
| Multilingual: reuses to overtake C1 at 0.10x / 0.16x | about 12 / 30 | about 9 / 16 |

What does not change: C7 stays last per input token (agglomerative), its per-token gap to C1 and to C2 keeps a confidence interval below zero, it never reaches the style persona C2 under any caching regime tested, and it never reaches C1 at the model's own 0.16x price with the English encoder. What does change: the number of reuses after which C7 overtakes repeated sampling is about half of what the paper and README state, the per-idea gain and the HDBSCAN count of C7 are larger (9 -> 13, so HDBSCAN no longer ranks C1 first), and the C7-minus-C1 HDBSCAN contrast per proposal changes sign (-0.012 -> +0.010, interval touching zero). A second, smaller filter issue (the word "sem" of the C2 identities is stripped from the ideas, 47 occurrences) moves one or two cluster counts and no verdict; it is reported here and not applied.

The published paper (PDF, DOI) is not altered: its abstract also says "any prompt-caching regime", which section 5 of the same paper qualifies. A new edition that carries the folded numbers is the author's decision. The registered pipeline stays the default; the fold is the option `domain_blind.fold_accents`.

**Português (BR).** O filtro "domain-blind" do escore registrado (`code/score_pilot.py`) comparava palavras com acento contra uma lista sem acento: a palavra-semente "biomimetico" era removida das ideias, "biomimético" não (cerca de 80 ocorrências escapavam). Os escores congelados, o artigo e o README foram derivados com esse filtro e ficam como publicados. Os mesmos 180 registros congelados, reescorados com acento dobrado (`code/pilot_config_accentfold.json`, saídas em `data/amendment-2026-12-22/`), dão os valores da tabela acima (agglomerative 99/145/161 -> 99/149/166; HDBSCAN 11/2/9 -> 11/2/13; piso do cache do C7 5,425 -> 5,594; reusos para o C7 passar o C1 a 0,10x: cerca de 137 -> cerca de 67; no codificador multilíngue, 12 e 30 -> 9 e 16).

O que não muda: o C7 segue por último por token de entrada (agglomerative), a diferença por token contra o C1 e o C2 mantém intervalo abaixo de zero, ele nunca alcança a persona de estilo C2 em nenhum regime de cache testado e nunca alcança o C1 ao preço de 0,16x do próprio modelo com o codificador inglês. O que muda: o número de reusos para o C7 passar a amostragem repetida é cerca da metade do que o artigo e o README dizem, o ganho por ideia e a contagem HDBSCAN do C7 são maiores (9 -> 13; o HDBSCAN deixa de pôr o C1 em primeiro) e o contraste C7 menos C1 por proposta no HDBSCAN muda de sinal (-0,012 -> +0,010, intervalo tocando zero). Um segundo problema menor no filtro (a palavra "sem" das identidades do C2 é removida das ideias, 47 ocorrências) move uma ou duas contagens e nenhum veredito; fica registrado aqui e não aplicado.

O artigo publicado (PDF, DOI) não é alterado: o resumo diz também "any prompt-caching regime", que a seção 5 do mesmo artigo qualifica. Uma edição nova com os números dobrados é decisão do autor. O pipeline registrado segue como padrão; o ajuste é a opção `domain_blind.fold_accents`.
