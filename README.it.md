<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img alt="In questo pilota una specifica di dominio nel prompt rende il minor numero di gruppi per token in ingresso: 1,263, contro 5,263 del campionamento ripetuto e 7,601 delle persone di stile." src="assets/brand/banner-it-light.svg" width="100%">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

[![licenza del codice: Apache-2.0](https://img.shields.io/badge/codice-Apache--2.0-blue.svg)](LICENSE)
[![licenza dell'articolo: CC BY 4.0](https://img.shields.io/badge/articolo%20e%20figure-CC%20BY%204.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)
[![ci](https://github.com/ulissesflores/grounding-doesnt-pay/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21445129.svg)](https://doi.org/10.5281/zenodo.21445129)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18543/badge)](https://www.bestpractices.dev/projects/18543)

</div>

> [!NOTE]
> **Errata, 2026-12-22.** Il filtro "domain-blind" registrato confrontava parole accentate con un elenco senza accenti. Rivalutato con gli accenti ripiegati il verdetto resta, ma gli usi totali necessari perché C7 superi il campionamento ripetuto scendono da circa 137 a circa 67 (clustering agglomerativo, codificatore inglese, lettura a 0,10x), e i conteggi di cluster di C7 salgono (161 -> 166 agglomerative, 9 -> 13 HDBSCAN). I numeri pubblicati qui sotto sono quelli registrati; vedi [`ERRATA.md`](ERRATA.md). La correzione dello stesso giorno limita anche due affermazioni qui sotto: C7 resta sotto la persona di stile con qualsiasi numero di usi totali nel clustering agglomerativo e con HDBSCAN e il codificatore multilingue, ma non con HDBSCAN e il codificatore inglese (lì C2 ha 2 gruppi e C7 lo supera con 2-3 usi totali), e il guadagno per proposta non si inverte più con HDBSCAN e il codificatore inglese.

> [!IMPORTANT]
> **Risultato.** In un pilota congelato (un modello, due richieste creative, 180 idee per braccio), mettere una specifica di dominio nel prompt è costato **6,8x** i token in ingresso del semplice campionamento ripetuto e ha reso **1,63x** i gruppi con il codificatore inglese (161 contro 99). Per 1k token in ingresso sono **1,263** gruppi, contro **5,263** del campionamento ripetuto e **7,601** di una persona di stile. L'ancoraggio aggiunge gruppi; non li ripaga.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img alt="6,8x token in ingresso; 1,63x gruppi con il codificatore inglese, 161 contro 99, tetto di 1,8x; 1,263 gruppi per 1k token in ingresso per C7, l'ultimo dei tre bracci; 5,425, il caso migliore per C7 con cache riusata senza limite e lettura a 0,10x (codificatore inglese), ancora sotto i 7,601 di C2." src="assets/brand/cards-it-light.svg" width="100%">
</picture>

Articolo: [`docs/paper/paper-final.pdf`](docs/paper/paper-final.pdf) (in inglese, prima edizione, luglio 2026; una seconda edizione è in preparazione), *Grounding Doesn't Pay: A Token-Matched Negative Result on Creative Diversity*. Cita il DOI [`10.5281/zenodo.21445129`](https://doi.org/10.5281/zenodo.21445129).

## Cosa apporta

1. **Una contabilità per token di una specifica di dominio nel contesto.** I tre bracci ricevono lo stesso numero di idee, quindi la differenza di costo è evidente: C7 legge 127.470 token in ingresso, C1 ne legge 18.810.
2. **Due algoritmi di raggruppamento e due codificatori, affiancati.** L'ordine dei bracci cambia con l'algoritmo; la posizione di C7 rispetto al campionamento ripetuto non cambia.
3. **Un pacchetto che chiunque verifica offline.** I 180 record di generazione sono sigillati con SHA-256; i numeri dell'articolo sono controllati contro i punteggi congelati e le figure ridisegnate in pochi secondi, e i punteggi stessi si possono rideterminare con la Via 2, più pesante.

## In sintesi

| | |
|---|---|
| Domanda | Una specifica di dominio nel contesto compra diversità creativa per token in ingresso? |
| Bracci | **C1** campionamento ripetuto di un prompt generico; **C2** una persona di stile senza conoscenza di dominio; **C7-proxy** una specifica di dominio completa (dominio, modo, persona) nel contesto |
| Modello e dati | Grok-4.20 (senza ragionamento), temperatura 0,9, due richieste creative, 90 idee per braccio e richiesta, 180 per braccio; costo totale registrato di US$ 0,26 |
| Punteggio | Gruppi distinti di embedding (agglomerativo e HDBSCAN) delle idee, che sono in portoghese: un codificatore MiniLM inglese, con un codificatore multilingue come verifica; nessun giudice umano o di modello e nessuna misura di qualità o novità |
| Metrica decisiva | Gruppi per 1k token in ingresso, a parità di numero di idee |
| Risultato | C7 sta sotto il campionamento ripetuto in tutti i 12 confronti senza cache (4 punteggi x 3 unità di budget), mai primo, ultimo in 11 |

## Guardalo

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Terminale: il controllo di integrità stampa CHAIN INTACT e i test dei numeri stampano 16/16 passed." src="assets/demo/verify-light.gif" width="100%">
</picture>

## Avvio rapido

```bash
pip install -r requirements.txt          # matplotlib, per le figure
python run_all.py                        # sigillo, numeri dell'articolo, figure
```

Le ultime righe del controllo del sigillo e, poi, dei test:

```text
CHAIN INTACT
...
20/20 passed
```

`run_all.py` verifica la catena di integrità, controlla ogni numero dell'articolo in `tests/test_paper_numbers.py` contro i dati congelati e ridisegna le due figure dell'articolo (i loro byte variano tra versioni di matplotlib; restano fuori dal sigillo). La Via 2 reincorpora e riraggruppa i record congelati e richiede le dipendenze pesanti: `pip install -r requirements.txt -r requirements-full.txt` e `python run_all.py --with-rescore`. Confronta solo i conteggi di gruppi della linea di base; non è un controllo bit per bit. Vedi [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Risultati

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-it-dark.svg">
  <img alt="Gruppi per 1k token in ingresso per braccio, raggruppamento agglomerativo: C1 5,263, C2 7,601, C7 1,263. HDBSCAN: C1 0,585, C2 0,105, C7 0,071; C7 è di nuovo ultimo." src="assets/brand/chart-it-light.svg" width="100%">
</picture>

| Braccio | Token in ingresso | Gruppi (agglomerativo / HDBSCAN) | Gruppi per idea (agglomerativo) | Gruppi per 1k token in ingresso (agglomerativo / HDBSCAN) |
|---|---:|---:|---:|---:|
| C1 campionamento ripetuto | 18.810 | 99 / 11 | 0,550 | 5,263 / 0,585 |
| C2 persona di stile | 19.076 | 145 / 2 | 0,806 | 7,601 / 0,105 |
| C7-proxy specifica di dominio | 127.470 | 161 / 9 | 0,894 | 1,263 / 0,071 |

Ciò che i dati congelati sostengono, con cifre selezionate verificate in `tests/test_paper_numbers.py` o in `assets/brand/test_brand_numbers.py`:

- **Per token, C7 perde contro il campionamento ripetuto in ogni confronto senza cache.** Quattro punteggi (due algoritmi, due codificatori) per tre unità di budget (token in ingresso, token totali, US$): C7 sta sotto C1 in 12 su 12 e mai primo. È ultimo tra i tre bracci in 11; l'eccezione è HDBSCAN con il codificatore inglese per US$, dove C7 (50,6 gruppi per US$) sta appena sopra C2 (49,5), e C2 ha lì solo 2 gruppi.
- **Per idea, il guadagno è reale, ma stretto.** Nella vista agglomerativa con il codificatore inglese, C7 ha 161 gruppi su 180 idee contro 99 di C1: +0,344 per idea, e il tetto che 180 idee pongono sui 99 gruppi di C1 è 1,8x (il codificatore multilingue dà 141 contro 66, 2,14x, e un tetto di 2,73x; il rapporto di 6,8x sui token è maggiore di entrambi). L'articolo riporta medie bootstrap di +0,19 (intervallo da 0,13 a 0,26) e +0,26 con il codificatore multilingue; il ricampionamento riduce un conteggio di gruppi distinti, quindi quelle medie e il deficit per token di -2,89 contro i -4,00 osservati stanno più vicini allo zero dei conteggi, e i loro intervalli non contengono le differenze osservate. Leggi la direzione, non l'ampiezza. Con il codificatore inglese, il risultato registrato di HDBSCAN inverte il guadagno (9 gruppi contro 11); con gli accenti ripiegati C7 ha 13 contro 11 e il contrasto è indistinguibile da zero (vedi [`ERRATA.md`](ERRATA.md)). Nel clustering agglomerativo, la differenza registrata rispetto alla persona di stile C2 è +0,045 con un intervallo che include lo zero.
- **La cache riduce il divario, ma con il clustering agglomerativo C7 non raggiunge la persona di stile.** Con una specifica in cache una volta (scritta a 1,25x, letta a 0,10x o 0,16x), C7 resta sotto C2 con qualsiasi numero di usi totali, a entrambi i prezzi di lettura e con entrambi i codificatori, nel clustering agglomerativo (caso migliore di 5,425 contro 7,601 con il codificatore inglese). Non vale con HDBSCAN e il codificatore inglese: lì C2 ha solo 2 gruppi e C7 lo supera con 3 usi totali (2 con il punteggio a accenti ripiegati di [`ERRATA.md`](ERRATA.md)). Rispetto al campionamento ripetuto, dipende dal codificatore e dal prezzo di lettura. Codificatore inglese, il calcolo dell'articolo: C7 supera C1 solo dopo circa 137 usi totali identici con lettura a 0,10x (limite di 5,425 contro 5,263), e mai alla tariffa di 0,16x indicata per il modello (limite di 4,448). Codificatore multilingue: dopo circa 12 usi totali a 0,10x e circa 30 a 0,16x (circa 9 e 15 con il punteggio a accenti ripiegati). Nel pilota, le 60 chiamate di C7 hanno usato 53 identità di origine, quindi una specifica è stata usata in media 1,1 volte. Queste cifre sono illustrative, derivate dai token registrati, non da una fattura. L'abstract dell'articolo dice "qualsiasi regime di cache del prompt"; la sua sezione 5 riporta le eccezioni del codificatore inglese, e questa pagina e [`ERRATA.md`](ERRATA.md) riportano i casi multilingue e HDBSCAN.

## Cosa si afferma e cosa no

- **Affermato.** In questo pilota, a parità di idee, la specifica di dominio rende meno gruppi per token in ingresso senza cache del campionamento ripetuto, con entrambi gli algoritmi, entrambi i codificatori e le tre unità di budget. Rende più gruppi per idea nella vista agglomerativa e, con una cache molto riusata, può superare il campionamento ripetuto per token, ma non la persona di stile nel clustering agglomerativo.
- **Delimitato.** *Quale* braccio economico arriva primo dipende dall'algoritmo (C2 con l'agglomerativo, C1 con HDBSCAN). La registrazione chiedeva un ordine dei bracci valido con entrambi gli algoritmi; quel criterio è fallito (`ordering.invariant` è `false` in `data/pilot_scores.json`). Resta l'affermazione più stretta qui sopra.
- **"Token-matched" significa normalizzato.** I bracci hanno lo stesso numero di idee e budget in ingresso diversi; nessuno ha dato a C1 i campioni extra che i 127.470 token di C7 avrebbero comprato. Il risultato è una resa per token, non un esperimento a budget uguale.
- **Il trattamento è un pacchetto.** C7-proxy cambia insieme il testo di dominio, la lunghezza del prompt, il modo e la persona, e attinge a 53 identità di origine distinte contro 39 di C2 e 1 di C1. I dieci domini sono tutti di edilizia e progettazione (architettura, ingegneria civile e strutturale, urbanistica, interni, paesaggistica, acustica, illuminazione e ventilazione, facciate). Non isola l'"ancoraggio" ed è un proxy nel contesto, non un recupero. Il recupero mirato non è stato provato.
- **Non si afferma.** Che l'ancoraggio sia inutile su qualsiasi metrica; che il risultato valga oltre Grok-4.20, due richieste creative e un solo schema di specifica; che un conteggio di gruppi misuri creatività o qualità (manca un ancoraggio umano o di novità); che i punteggi siano liberi dal codificatore e dalle soglie, che cambiano l'ordine dei bracci e la classifica della distanza del coseno.

## Integrità

Il sigillo è un albero di Merkle e catena di hash SHA-256 su cinque fasi (codice, registrazione, generazione, punteggi, articolo). `python scripts/verify_chain.py` lo ricalcola dai file su disco ed esce con errore se un byte è cambiato. La fase di generazione è evidenza congelata: un LLM a temperatura 0,9 non è riproducibile bit a bit, quindi il sigillo mostra che i 180 record non sono stati alterati, non che si rigenerano. I punteggi sono ciò che si può rideterminare.

Il sigillo **non** copre il README, `REPRODUCIBILITY.md`, le figure, i metadati di citazione né `runs/`, e non mostra quando è stato scritto il testo della registrazione: `data/PREREGISTRATION.md` è la copia di lavoro del disegno registrato e contiene anche le note di esecuzione, il verdetto e l'emendamento del 2026-07-08. Questo repository non ha un timestamp indipendente della versione precedente, quindi leggi "pre-registrato" come la registrazione dell'autore. La registrazione parla di 90 idee per braccio; l'esecuzione ne ha 90 per braccio e richiesta, 180 per braccio. Dettagli: [`PROVENANCE.md`](PROVENANCE.md), [`docs/adr/0003-scope-of-the-claims-and-what-the-seal-covers.md`](docs/adr/0003-scope-of-the-claims-and-what-the-seal-covers.md) (in inglese).

## Struttura del repository

```text
data/           pilota congelato: record, punteggi, post hoc, registrazione, rivalutazioni di robustezza
code/           l'harness (lo script di generazione è evidenza del metodo, non eseguibile qui)
scripts/        figure, rivalutazione e il sigillo (build_chain.py, verify_chain.py)
tests/          ogni numero dell'articolo contro i dati congelati (solo libreria standard)
assets/brand/   immagini del README, disegnate da data/pilot_scores.json, e i loro test
assets/demo/    le registrazioni del terminale (copioni vhs e GIF)
docs/paper/     l'articolo pubblicato (PDF e DOCX)
docs/adr/       decisioni
runs/           il registro dell'esecuzione sigillata
```

## Autore

**Carlos Ulisses Flores**, Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/Website-ulissesflores.com-1f6feb)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes%20CV-CNPq-0a7d3c)](http://lattes.cnpq.br/6905246706890561)

## Citazione

Cita il DOI del concetto [`10.5281/zenodo.21445129`](https://doi.org/10.5281/zenodo.21445129), che punta sempre alla versione più recente (vedi [`CITATION.cff`](CITATION.cff)):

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

## Licenza

Codice sorgente sotto **Apache-2.0** ([`LICENSE`](LICENSE)); testo e figure dell'articolo sotto **CC BY 4.0** ([`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)). Vedi il [`NOTICE`](NOTICE). Il marchio del laboratorio non è coperto da nessuna delle due licenze.
