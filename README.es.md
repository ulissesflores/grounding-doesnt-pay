<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img alt="En este piloto, una especificación de dominio en el prompt rinde el menor número de grupos por token de entrada: 1,263, frente a 5,263 del muestreo repetido y 7,601 de las personas de estilo." src="assets/brand/banner-es-light.svg" width="100%">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

[![licencia del código: Apache-2.0](https://img.shields.io/badge/c%C3%B3digo-Apache--2.0-blue.svg)](LICENSE)
[![licencia del artículo: CC BY 4.0](https://img.shields.io/badge/art%C3%ADculo%20y%20figuras-CC%20BY%204.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)
[![ci](https://github.com/ulissesflores/grounding-doesnt-pay/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21445129.svg)](https://doi.org/10.5281/zenodo.21445129)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18543/badge)](https://www.bestpractices.dev/projects/18543)

</div>

> [!NOTE]
> **Fe de erratas, 2026-12-22.** El filtro "domain-blind" registrado comparaba palabras con acento contra una lista sin acento. Reevaluado con los acentos plegados el veredicto se mantiene, pero los usos totales necesarios para que C7 supere al muestreo repetido bajan de unos 137 a unos 67 (agrupamiento aglomerativo, codificador en inglés, lectura a 0,10x), y los conteos de clústeres de C7 suben (161 -> 166 agglomerative, 9 -> 13 HDBSCAN). Las cifras publicadas abajo son las registradas; véase [`ERRATA.md`](ERRATA.md). La corrección del mismo día también limita dos afirmaciones de abajo: C7 queda por debajo de la persona de estilo con cualquier número de usos totales en el agrupamiento aglomerativo y en HDBSCAN con el codificador multilingüe, pero no en HDBSCAN con el codificador en inglés (C2 tiene 2 grupos allí y C7 lo supera con 2 a 3 usos totales), y la ganancia por propuesta deja de invertirse en HDBSCAN con el codificador en inglés.

> [!IMPORTANT]
> **Hallazgo.** En un piloto congelado (un modelo, dos consultas creativas, 180 ideas por brazo), poner una especificación de dominio en el prompt costó **6,8x** los tokens de entrada del muestreo repetido simple y rindió **1,63x** los grupos con el codificador en inglés (161 frente a 99). Por cada 1k tokens de entrada son **1,263** grupos, frente a **5,263** del muestreo repetido y **7,601** de una persona de estilo. El anclaje añade grupos; no los paga.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-es-dark.svg">
  <img alt="6,8x tokens de entrada; 1,63x grupos con el codificador en inglés, 161 frente a 99, techo de 1,8x; 1,263 grupos por 1k tokens de entrada en C7, el último de los tres brazos; 5,425, el mejor caso de C7 con caché reutilizada sin límite y lectura a 0,10x (codificador inglés), aún por debajo de los 7,601 de C2." src="assets/brand/cards-es-light.svg" width="100%">
</picture>

Artículo: [`docs/paper/paper-final.pdf`](docs/paper/paper-final.pdf) (en inglés, primera edición, julio de 2026; una segunda edición está en preparación), *Grounding Doesn't Pay: A Token-Matched Negative Result on Creative Diversity*. Cita el DOI [`10.5281/zenodo.21445129`](https://doi.org/10.5281/zenodo.21445129).

## Qué aporta

1. **Una contabilidad por token de una especificación de dominio en el contexto.** Los tres brazos reciben el mismo número de ideas, así que la diferencia de coste queda a la vista: C7 lee 127.470 tokens de entrada, C1 lee 18.810.
2. **Dos algoritmos de agrupamiento y dos codificadores, lado a lado.** El orden de los brazos cambia con el algoritmo; la posición de C7 frente al muestreo repetido no cambia.
3. **Un paquete que cualquiera comprueba sin conexión.** Los 180 registros de generación están sellados con SHA-256; los números del artículo se comprueban contra las puntuaciones congeladas y las figuras se redibujan en pocos segundos, y las propias puntuaciones pueden rederivarse con la Vía 2, más pesada.

## De un vistazo

| | |
|---|---|
| Pregunta | ¿Una especificación de dominio en el contexto compra diversidad creativa por token de entrada? |
| Brazos | **C1** muestreo repetido de un prompt genérico; **C2** una persona de estilo sin conocimiento de dominio; **C7-proxy** una especificación de dominio completa (dominio, modo, persona) en el contexto |
| Modelo y datos | Grok-4.20 (sin razonamiento), temperatura 0,9, dos consultas creativas, 90 ideas por brazo y consulta, 180 por brazo; coste total registrado de US$ 0,26 |
| Puntuación | Grupos distintos de embeddings (aglomerativo y HDBSCAN) de las ideas, que están en portugués: un codificador MiniLM en inglés, con un codificador multilingüe como comprobación; sin juez humano ni de modelo y sin medida de calidad o novedad |
| Métrica decisiva | Grupos por 1k tokens de entrada, con el mismo número de ideas |
| Resultado | C7 queda por debajo del muestreo repetido en las 12 comparaciones sin caché (4 puntuaciones x 3 unidades de presupuesto), nunca primero, último en 11 |

## Míralo

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Terminal: la comprobación de integridad imprime CHAIN INTACT y las pruebas de números imprimen 16/16 passed." src="assets/demo/verify-light.gif" width="100%">
</picture>

## Inicio rápido

```bash
pip install -r requirements.txt          # matplotlib, para las figuras
python run_all.py                        # sello, números del artículo, figuras
```

Las últimas líneas de la comprobación del sello y, después, de las pruebas:

```text
CHAIN INTACT
...
20/20 passed
```

`run_all.py` verifica la cadena de integridad, comprueba cada número del artículo en `tests/test_paper_numbers.py` contra los datos congelados y redibuja las dos figuras del artículo (sus bytes varían entre versiones de matplotlib; quedan fuera del sello). La Vía 2 reincrusta y reagrupa los registros congelados y exige las dependencias pesadas: `pip install -r requirements.txt -r requirements-full.txt` y `python run_all.py --with-rescore`. Compara solo los recuentos de grupos de la línea base; no es una comprobación bit a bit. Véase [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Resultados

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-es-dark.svg">
  <img alt="Grupos por 1k tokens de entrada por brazo, agrupamiento aglomerativo: C1 5,263, C2 7,601, C7 1,263. HDBSCAN: C1 0,585, C2 0,105, C7 0,071; C7 queda último otra vez." src="assets/brand/chart-es-light.svg" width="100%">
</picture>

| Brazo | Tokens de entrada | Grupos (aglomerativo / HDBSCAN) | Grupos por idea (aglomerativo) | Grupos por 1k tokens de entrada (aglomerativo / HDBSCAN) |
|---|---:|---:|---:|---:|
| C1 muestreo repetido | 18.810 | 99 / 11 | 0,550 | 5,263 / 0,585 |
| C2 persona de estilo | 19.076 | 145 / 2 | 0,806 | 7,601 / 0,105 |
| C7-proxy especificación de dominio | 127.470 | 161 / 9 | 0,894 | 1,263 / 0,071 |

Lo que sustentan los datos congelados, con cifras seleccionadas comprobadas en `tests/test_paper_numbers.py` o en `assets/brand/test_brand_numbers.py`:

- **Por token, C7 pierde ante el muestreo repetido en todas las comparaciones sin caché.** Cuatro puntuaciones (dos algoritmos, dos codificadores) por tres unidades de presupuesto (tokens de entrada, tokens totales, US$): C7 queda por debajo de C1 en 12 de 12 y nunca primero. Es el último de los tres brazos en 11; la excepción es HDBSCAN con el codificador en inglés por US$, donde C7 (50,6 grupos por US$) queda apenas por encima de C2 (49,5), y C2 tiene solo 2 grupos allí.
- **Por idea, la ganancia es real, pero estrecha.** En la vista aglomerativa con el codificador en inglés, C7 tiene 161 grupos en 180 ideas frente a 99 de C1: +0,344 por idea, y el techo que 180 ideas imponen sobre los 99 grupos de C1 es 1,8x (el codificador multilingüe da 141 frente a 66, 2,14x, y un techo de 2,73x; la razón de 6,8x en tokens es mayor que ambas). El artículo informa medias de bootstrap de +0,19 (intervalo de 0,13 a 0,26) y +0,26 con el codificador multilingüe; el remuestreo reduce un recuento de grupos distintos, así que esas medias y el déficit por token de -2,89 frente a los -4,00 observados, quedan más cerca de cero que los recuentos, y sus intervalos no contienen las diferencias observadas. Lee la dirección, no la anchura. Con el codificador en inglés, el resultado registrado de HDBSCAN invierte la ganancia (9 grupos frente a 11); con los acentos plegados C7 tiene 13 frente a 11 y el contraste es indistinguible de cero (véase [`ERRATA.md`](ERRATA.md)). En el agrupamiento aglomerativo, la diferencia registrada frente a la persona de estilo C2 es +0,045 con un intervalo que incluye el cero.
- **La caché estrecha la brecha, pero con agrupamiento aglomerativo C7 no alcanza a la persona de estilo.** Con una especificación en caché una vez (escrita a 1,25x, leída a 0,10x o 0,16x), C7 queda por debajo de C2 con cualquier número de usos totales, con los dos precios de lectura y los dos codificadores, en el agrupamiento aglomerativo (mejor caso de 5,425 frente a 7,601 con el codificador en inglés). Eso no vale en HDBSCAN con el codificador en inglés: C2 tiene solo 2 grupos allí, y C7 lo supera con 3 usos totales (2 con la puntuación con acentos plegados de [`ERRATA.md`](ERRATA.md)). Frente al muestreo repetido, depende del codificador y del precio de lectura. Codificador en inglés, el cálculo del artículo: C7 supera a C1 solo tras unos 137 usos totales idénticos con lectura a 0,10x (límite de 5,425 frente a 5,263), y nunca a la tarifa de 0,16x que se indica para el modelo (límite de 4,448). Codificador multilingüe: tras unos 12 usos totales a 0,10x y unos 30 a 0,16x (unos 9 y 15 con la puntuación con acentos plegados). En el piloto, las 60 llamadas de C7 usaron 53 identidades de origen, así que una especificación se usó 1,1 veces de media. Estas cifras son ilustrativas, derivadas de los tokens registrados, no de una factura. El resumen del artículo dice "cualquier régimen de caché de prompt"; su sección 5 trae las excepciones del codificador en inglés, y esta página y [`ERRATA.md`](ERRATA.md) traen los casos multilingüe y HDBSCAN.

## Qué se afirma y qué no

- **Afirmado.** En este piloto, con el mismo número de ideas, la especificación de dominio rinde menos grupos por token de entrada sin caché que el muestreo repetido, con los dos algoritmos, los dos codificadores y las tres unidades de presupuesto. Rinde más grupos por idea en la vista aglomerativa y, con una caché muy reutilizada, puede superar al muestreo repetido por token, pero no a la persona de estilo con agrupamiento aglomerativo.
- **Acotado.** *Qué* brazo barato queda primero depende del algoritmo (C2 en el aglomerativo, C1 en HDBSCAN). El registro pedía un orden de los brazos que valiera con los dos algoritmos; ese criterio falló (`ordering.invariant` es `false` en `data/pilot_scores.json`). Lo que queda es la afirmación más estrecha de arriba.
- **"Token-matched" significa normalizado.** Los brazos tienen el mismo número de ideas y presupuestos de entrada distintos; nadie dio a C1 las muestras extra que comprarían los 127.470 tokens de C7. El resultado es un rendimiento por token, no un experimento de presupuesto igual.
- **El tratamiento es un paquete.** C7-proxy cambia a la vez el texto de dominio, la longitud del prompt, el modo y la persona, y usa 53 identidades de origen distintas frente a 39 de C2 y 1 de C1. Los diez dominios son todos de construcción y diseño (arquitectura, ingeniería civil y estructural, urbanismo, interiores, paisajismo, acústica, iluminación y ventilación, fachadas). No aísla el "anclaje" y es un proxy en el contexto, no recuperación. La recuperación dirigida no se probó.
- **No se afirma.** Que el anclaje sea inútil en cualquier métrica; que el resultado valga más allá de Grok-4.20, dos consultas creativas y un marco de especificación; que un recuento de grupos mida creatividad o calidad (no hay ancla humana ni de novedad); que las puntuaciones estén libres del codificador y de los umbrales, que cambian el orden de los brazos y el ranking de distancia del coseno.

## Integridad

El sello es un árbol de Merkle y cadena de hashes SHA-256 sobre cinco etapas (código, registro, generación, puntuaciones, artículo). `python scripts/verify_chain.py` lo recalcula a partir de los archivos en disco y sale con error si un byte cambió. La etapa de generación es evidencia congelada: un LLM a temperatura 0,9 no es reproducible bit a bit, así que el sello muestra que los 180 registros no fueron alterados, no que se regeneren. Las puntuaciones son lo que se puede rederivar.

El sello **no** cubre el README, `REPRODUCIBILITY.md`, las figuras, los metadatos de cita ni `runs/`, y no muestra cuándo se escribió el texto del registro: `data/PREREGISTRATION.md` es la copia de trabajo del diseño registrado y también contiene las notas de ejecución, el veredicto y la enmienda de 2026-07-08. Este repositorio no tiene sello de tiempo independiente de la versión anterior, así que lee "preregistrado" como el registro de la autoría. El registro habla de 90 ideas por brazo; la ejecución tiene 90 por brazo y consulta, 180 por brazo. Detalles: [`PROVENANCE.md`](PROVENANCE.md), [`docs/adr/0003-scope-of-the-claims-and-what-the-seal-covers.md`](docs/adr/0003-scope-of-the-claims-and-what-the-seal-covers.md) (en inglés).

## Estructura del repositorio

```text
data/           piloto congelado: registros, puntuaciones, post hoc, registro, reevaluaciones de robustez
code/           el arnés (el script de generación es evidencia del método, no ejecutable aquí)
scripts/        figuras, reevaluación y el sello (build_chain.py, verify_chain.py)
tests/          cada número del artículo contra los datos congelados (solo biblioteca estándar)
assets/brand/   imágenes del README, dibujadas a partir de data/pilot_scores.json, y sus pruebas
assets/demo/    las grabaciones de terminal (guiones vhs y GIF)
docs/paper/     el artículo publicado (PDF y DOCX)
docs/adr/       decisiones
runs/           el registro de la ejecución sellada
```

## Autoría

**Carlos Ulisses Flores**, Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/Website-ulissesflores.com-1f6feb)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes%20CV-CNPq-0a7d3c)](http://lattes.cnpq.br/6905246706890561)

## Cita

Cita el DOI del concepto [`10.5281/zenodo.21445129`](https://doi.org/10.5281/zenodo.21445129), que siempre apunta a la versión más reciente (véase [`CITATION.cff`](CITATION.cff)):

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

## Licencia

Código fuente bajo **Apache-2.0** ([`LICENSE`](LICENSE)); texto y figuras del artículo bajo **CC BY 4.0** ([`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)). Véase el [`NOTICE`](NOTICE). La marca del laboratorio no está cubierta por ninguna de las dos licencias.
