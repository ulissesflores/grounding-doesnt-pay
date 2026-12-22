<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-pt-BR-dark.svg">
  <img alt="Neste piloto, uma especificação de domínio no prompt rende o menor número de grupos por token de entrada: 1,263, contra 5,263 da amostragem repetida e 7,601 das personas de estilo." src="assets/brand/banner-pt-BR-light.svg" width="100%">
</picture>

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

[![licença do código: Apache-2.0](https://img.shields.io/badge/c%C3%B3digo-Apache--2.0-blue.svg)](LICENSE)
[![licença do artigo: CC BY 4.0](https://img.shields.io/badge/artigo%20e%20figuras-CC%20BY%204.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)
[![ci](https://github.com/ulissesflores/grounding-doesnt-pay/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21445129.svg)](https://doi.org/10.5281/zenodo.21445129)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18543/badge)](https://www.bestpractices.dev/projects/18543)

</div>

> [!NOTE]
> **Errata, 2026-12-22.** O filtro "domain-blind" registrado comparava palavras com acento contra uma lista sem acento. Reescorado com acento dobrado, o veredito se mantém, mas os usos totais para o C7 passar a amostragem repetida caem de cerca de 137 para cerca de 67 (agrupamento aglomerativo, codificador inglês, leitura a 0,10x), e as contagens de clusters do C7 sobem (161 -> 166 agglomerative, 9 -> 13 HDBSCAN). Os números publicados abaixo são os registrados; veja [`ERRATA.md`](ERRATA.md). A correção do mesmo dia também limita duas afirmações abaixo: o C7 fica abaixo da persona de estilo com qualquer número de usos totais no agrupamento aglomerativo e no HDBSCAN com o codificador multilíngue, mas não no HDBSCAN com o codificador inglês (o C2 tem 2 grupos ali e o C7 o passa com 2 a 3 usos totais), e o ganho por proposta deixa de inverter no HDBSCAN com o codificador inglês.

> [!IMPORTANT]
> **Achado.** Em um piloto congelado (um modelo, duas consultas criativas, 180 ideias por braço), colocar uma especificação de domínio no prompt custou **6,8x** os tokens de entrada da amostragem repetida simples e rendeu **1,63x** os grupos com o codificador em inglês (161 contra 99). Por 1k tokens de entrada, são **1,263** grupos, contra **5,263** da amostragem repetida e **7,601** de uma persona de estilo. A ancoragem acrescenta grupos; não paga por eles.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-pt-BR-dark.svg">
  <img alt="6,8x tokens de entrada; 1,63x grupos com o codificador em inglês, 161 contra 99, teto de 1,8x; 1,263 grupos por 1k tokens de entrada no C7, o último dos três braços; 5,425, o melhor caso do C7 com cache reusado sem limite e leitura a 0,10x (codificador inglês), ainda abaixo dos 7,601 do C2." src="assets/brand/cards-pt-BR-light.svg" width="100%">
</picture>

Artigo: [`docs/paper/paper-final.pdf`](docs/paper/paper-final.pdf) (em inglês, primeira edição, julho de 2026; uma segunda edição está em preparação), *Grounding Doesn't Pay: A Token-Matched Negative Result on Creative Diversity*. Cite o DOI [`10.5281/zenodo.21445129`](https://doi.org/10.5281/zenodo.21445129).

## O que isto contribui

1. **Uma contabilidade por token de uma especificação de domínio no contexto.** Os três braços recebem o mesmo número de ideias, então a diferença de custo fica à vista: o C7 lê 127.470 tokens de entrada, o C1 lê 18.810.
2. **Dois algoritmos de agrupamento e dois codificadores, lado a lado.** A ordem dos braços muda com o algoritmo; a posição do C7 diante da amostragem repetida não muda.
3. **Um pacote que qualquer pessoa confere offline.** Os 180 registros de geração são selados com SHA-256; os números do artigo são conferidos contra as pontuações congeladas e as figuras são redesenhadas em poucos segundos, e as próprias pontuações podem ser rederivadas com a Trilha 2, mais pesada.

## Em resumo

| | |
|---|---|
| Pergunta | Uma especificação de domínio no contexto compra diversidade criativa por token de entrada? |
| Braços | **C1** amostragem repetida de um prompt genérico; **C2** uma persona de estilo sem conhecimento de domínio; **C7-proxy** uma especificação de domínio completa (domínio, modo, persona) no contexto |
| Modelo e dados | Grok-4.20 (sem raciocínio), temperatura 0,9, duas consultas criativas, 90 ideias por braço e consulta, 180 por braço; custo total registrado de US$ 0,26 |
| Pontuação | Grupos distintos de embeddings (aglomerativo e HDBSCAN) das ideias, que estão em português: um codificador MiniLM em inglês, com um codificador multilíngue como conferência; sem juiz humano ou de modelo e sem medida de qualidade ou novidade |
| Métrica decisiva | Grupos por 1k tokens de entrada, com o mesmo número de ideias |
| Resultado | O C7 fica abaixo da amostragem repetida em todas as 12 comparações sem cache (4 pontuações x 3 unidades de orçamento), nunca em primeiro, em último em 11 |

## Veja

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Terminal: a verificação de integridade imprime CHAIN INTACT e os testes de números imprimem 16/16 passed." src="assets/demo/verify-light.gif" width="100%">
</picture>

## Início rápido

```bash
pip install -r requirements.txt          # matplotlib, para as figuras
python run_all.py                        # selo, números do artigo, figuras
```

As últimas linhas da verificação do selo e, depois, dos testes:

```text
CHAIN INTACT
...
20/20 passed
```

O `run_all.py` verifica a cadeia de integridade, confere cada número do artigo em `tests/test_paper_numbers.py` contra os dados congelados e redesenha as duas figuras do artigo (os bytes variam entre versões do matplotlib; elas ficam fora do selo). A Trilha 2 reincorpora e reagrupa os registros congelados e exige as dependências pesadas: `pip install -r requirements.txt -r requirements-full.txt` e `python run_all.py --with-rescore`. Ela compara apenas as contagens de grupos da linha de base; não é uma verificação bit a bit. Veja [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Resultados

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-pt-BR-dark.svg">
  <img alt="Grupos por 1k tokens de entrada por braço, agrupamento aglomerativo: C1 5,263, C2 7,601, C7 1,263. HDBSCAN: C1 0,585, C2 0,105, C7 0,071; o C7 fica em último de novo." src="assets/brand/chart-pt-BR-light.svg" width="100%">
</picture>

| Braço | Tokens de entrada | Grupos (aglomerativo / HDBSCAN) | Grupos por ideia (aglomerativo) | Grupos por 1k tokens de entrada (aglomerativo / HDBSCAN) |
|---|---:|---:|---:|---:|
| C1 amostragem repetida | 18.810 | 99 / 11 | 0,550 | 5,263 / 0,585 |
| C2 persona de estilo | 19.076 | 145 / 2 | 0,806 | 7,601 / 0,105 |
| C7-proxy especificação de domínio | 127.470 | 161 / 9 | 0,894 | 1,263 / 0,071 |

O que os dados congelados sustentam, com valores selecionados conferidos em `tests/test_paper_numbers.py` ou em `assets/brand/test_brand_numbers.py`:

- **Por token, o C7 perde para a amostragem repetida em toda comparação sem cache.** Quatro pontuações (dois algoritmos, dois codificadores) por três unidades de orçamento (tokens de entrada, tokens totais, US$): o C7 fica abaixo do C1 em 12 de 12 e nunca em primeiro. Fica em último entre os três braços em 11; a exceção é o HDBSCAN com o codificador em inglês por US$, em que o C7 (50,6 grupos por US$) fica pouco acima do C2 (49,5), e o C2 tem só 2 grupos ali.
- **Por ideia, o ganho é real, mas estreito.** Na visão aglomerativa com o codificador em inglês, o C7 tem 161 grupos em 180 ideias contra 99 do C1: +0,344 por ideia, e o teto que 180 ideias impõem sobre os 99 grupos do C1 é 1,8x (o codificador multilíngue dá 141 contra 66, 2,14x, e um teto de 2,73x; a razão de 6,8x em tokens é maior que as duas). O artigo informa médias de bootstrap de +0,19 (intervalo de 0,13 a 0,26) e +0,26 com o codificador multilíngue; a reamostragem reduz uma contagem de grupos distintos, então essas médias e o déficit por token de -2,89 contra os -4,00 observados, ficam mais perto de zero que as contagens, e seus intervalos não contêm as diferenças observadas. Leia a direção, não a largura. Com o codificador inglês, o resultado registrado do HDBSCAN inverte o ganho (9 grupos contra 11); com acento dobrado o C7 tem 13 contra 11 e o contraste é indistinguível de zero (veja o [`ERRATA.md`](ERRATA.md)). No agrupamento aglomerativo, a diferença registrada diante da persona de estilo C2 é +0,045 com um intervalo que inclui zero.
- **O cache estreita a distância, mas, no agrupamento aglomerativo, o C7 não alcança a persona de estilo.** Com uma especificação em cache uma vez (escrita a 1,25x, lida a 0,10x ou 0,16x), o C7 fica abaixo do C2 com qualquer número de usos totais, nos dois preços de leitura e nos dois codificadores, no agrupamento aglomerativo (melhor caso de 5,425 contra 7,601 com o codificador em inglês). Isso não vale no HDBSCAN com o codificador em inglês: o C2 tem só 2 grupos ali, e o C7 o passa com 3 usos totais (2 com o escore de acento dobrado do [`ERRATA.md`](ERRATA.md)). Diante da amostragem repetida, depende do codificador e do preço de leitura. Codificador em inglês, o cálculo do artigo: o C7 passa o C1 só depois de cerca de 137 usos totais idênticos com leitura a 0,10x (limite de 5,425 contra 5,263), e nunca à taxa de 0,16x listada para o modelo (limite de 4,448). Codificador multilíngue: depois de cerca de 12 usos totais a 0,10x e cerca de 30 a 0,16x (cerca de 9 e 15 com o escore de acento dobrado). No piloto, as 60 chamadas do C7 usaram 53 identidades de origem, então uma especificação foi usada 1,1 vez em média. Esses números são ilustrativos, derivados dos tokens registrados, não de uma fatura. O resumo do artigo diz "qualquer regime de cache de prompt"; a seção 5 dele traz as exceções do codificador em inglês, e esta página e o [`ERRATA.md`](ERRATA.md) trazem os casos multilíngue e HDBSCAN.

## O que se afirma e o que não

- **Afirmado.** Neste piloto, com o mesmo número de ideias, a especificação de domínio rende menos grupos por token de entrada sem cache que a amostragem repetida, nos dois algoritmos, nos dois codificadores e nas três unidades de orçamento. Ela rende mais grupos por ideia na visão aglomerativa e, com um cache muito reusado, pode passar a amostragem repetida por token, mas não a persona de estilo no agrupamento aglomerativo.
- **Delimitado.** *Qual* braço barato fica em primeiro depende do algoritmo (o C2 no aglomerativo, o C1 no HDBSCAN). O registro pedia uma ordenação dos braços que valesse nos dois algoritmos; esse critério falhou (`ordering.invariant` é `false` em `data/pilot_scores.json`). O que resta é a afirmação mais estreita acima.
- **"Token-matched" quer dizer normalizado.** Os braços têm o mesmo número de ideias e orçamentos de entrada diferentes; ninguém deu ao C1 as amostras extras que os 127.470 tokens do C7 comprariam. O resultado é um rendimento por token, não um experimento de orçamento igual.
- **O tratamento é um pacote.** O C7-proxy muda juntos o texto de domínio, o tamanho do prompt, o modo e a persona, e usa 53 identidades de origem distintas contra 39 do C2 e 1 do C1. Os dez domínios são todos de construção e projeto (arquitetura, engenharia civil e estrutural, urbanismo, interiores, paisagismo, acústica, iluminação e ventilação, fachadas). Ele não isola a "ancoragem" e é um proxy no contexto, não recuperação. A recuperação direcionada não foi testada.
- **Não se afirma.** Que a ancoragem seja inútil em qualquer métrica; que o resultado valha além do Grok-4.20, de duas consultas criativas e de um arcabouço de especificação; que uma contagem de grupos meça criatividade ou qualidade (não há âncora humana nem de novidade); que as pontuações sejam livres do codificador e dos limiares, que mudam a ordem dos braços e o ranking de distância do cosseno.

## Integridade

O selo é uma árvore de Merkle e cadeia de hashes SHA-256 sobre cinco etapas (código, registro, geração, pontuações, artigo). `python scripts/verify_chain.py` o recalcula a partir dos arquivos em disco e sai com erro se um byte mudou. A etapa de geração é evidência congelada: um LLM a temperatura 0,9 não é reprodutível bit a bit, então o selo mostra que os 180 registros não foram alterados, não que eles se regeneram. As pontuações são o que se pode rederivar.

O selo **não** cobre o README, o `REPRODUCIBILITY.md`, as figuras, os metadados de citação nem `runs/`, e não mostra quando o texto do registro foi escrito: `data/PREREGISTRATION.md` é a cópia de trabalho do desenho registrado e também traz as notas de execução, o veredito e a emenda de 2026-07-08. Este repositório não tem carimbo de tempo independente da versão anterior, então leia "pré-registrado" como o registro da autoria. O registro fala em 90 ideias por braço; a execução tem 90 por braço e consulta, 180 por braço. Detalhes: [`PROVENANCE.md`](PROVENANCE.md), [`docs/adr/0003-scope-of-the-claims-and-what-the-seal-covers.md`](docs/adr/0003-scope-of-the-claims-and-what-the-seal-covers.md) (em inglês).

## Estrutura do repositório

```text
data/           piloto congelado: registros, pontuações, pós-hoc, registro, reavaliações de robustez
code/           o arcabouço (o script de geração é evidência do método, não executável aqui)
scripts/        figuras, reavaliação e o selo (build_chain.py, verify_chain.py)
tests/          cada número do artigo contra os dados congelados (só biblioteca padrão)
assets/brand/   imagens do README, desenhadas a partir de data/pilot_scores.json, e seus testes
assets/demo/    as gravações do terminal (roteiros vhs e GIFs)
docs/paper/     o artigo publicado (PDF e DOCX)
docs/adr/       decisões
runs/           o registro da execução selada
```

## Autoria

**Carlos Ulisses Flores**, Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/Website-ulissesflores.com-1f6feb)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes%20CV-CNPq-0a7d3c)](http://lattes.cnpq.br/6905246706890561)

## Citação

Cite o DOI do conceito [`10.5281/zenodo.21445129`](https://doi.org/10.5281/zenodo.21445129), que sempre aponta para a versão mais recente (veja [`CITATION.cff`](CITATION.cff)):

```bibtex
@misc{flores2026grounding,
  author       = {Flores, Carlos Ulisses},
  orcid        = {https://orcid.org/0000-0002-6034-7765},
  title        = {Grounding Doesn't Pay: A Token-Matched Negative Result on Creative Diversity},
  year         = {2026},
  howpublished = {Codex Hash Research Laboratory, replication package},
  url          = {https://github.com/ulissesflores/grounding-doesnt-pay},
  doi          = {10.5281/zenodo.21445129}
}
```

## Licença

Código-fonte sob **Apache-2.0** ([`LICENSE`](LICENSE)); texto e figuras do artigo sob **CC BY 4.0** ([`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)). Veja o [`NOTICE`](NOTICE). A marca do laboratório não é coberta por nenhuma das duas licenças.
