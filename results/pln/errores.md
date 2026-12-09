# Análisis de errores — experimento de PLN

Qué pierde cada configuración y por qué. Se analiza la Vista A (k = 5) con la anotación original, salvo donde se indica. Las cifras se reproducen con `python evaluation/pln_errores.py`; los ejemplos salen de revisar el top-5 de cada configuración pregunta por pregunta.

## Resumen

| # | Patrón | Afecta a | Evidencia principal |
|---|---|---|---|
| E1 | **Truncado del modelo de embeddings** | Densa con chunks de 300 | Recupera 28 % de los chunks con evidencia al inicio y 8 % si la evidencia está al final; BM25 no muestra diferencia |
| E2 | **Desajuste de vocabulario** | Todas, más la léxica | F5 (*emperador* vs *tlatoani*), F2 (*Grito de Independencia* vs *grito de Dolores*), T1 (*presidente* vs *presidenta*) |
| E3 | **Tema sin respuesta** | BM25 | C1 y C4: chunks del artículo correcto que no contienen las causas |
| E4 | **Desbalance en comparativas** | Todas | V1: las densas no traen nada olmeca; V2: BM25 y la híbrida no traen nada de Villa |
| E5 | **Evidencia dispersa** | Todas | Mediana de 4 artículos con evidencia por pregunta; 49 % de la evidencia no la recupera ninguna configuración |
| E6 | **Chunks partidos y duplicados** | Ventana 64 y densas | La ventana corta oraciones; el artículo duplicado ocupa lugares del top-5 |

---

## E1. Truncado del modelo de embeddings

El modelo (`paraphrase-multilingual-MiniLM-L12-v2`) solo lee 128 tokens. En un chunk de 300 palabras eso equivale a las **primeras 84 palabras** (mediana). El resto no influye en el vector.

Prueba: se toman todos los chunks del baseline que contienen al menos una oración de evidencia y se separan según dónde esté esa evidencia.

| Configuración | Evidencia en la parte leída | Evidencia solo en la parte truncada |
|---|---|---|
| Densa baseline | 19/67 en el top-5 (**28 %**) | 9/115 en el top-5 (**8 %**) |
| BM25 simple (control) | 8/67 (12 %) | 15/115 (13 %) |

- La densa recupera **3.6 veces más** los chunks cuya evidencia cae en la parte que lee (Fisher, OR = 4.7, p < 0.001).
- BM25 lee el chunk completo y no muestra diferencia (p = 1.0). Esto descarta que los chunks con evidencia al inicio sean simplemente "mejores".
- **63 % de los chunks con evidencia** (115/182) la tienen solo en la parte que el modelo no lee.

**Consecuencia:** para la densa, un chunk de 300 palabras es en la práctica un chunk de unas 84 palabras con 216 de relleno. Esto explica H2 desde otro ángulo: los chunks chicos (párrafos, ventana 64) caben casi completos en el modelo (86 % y 99 %), así que a igual cantidad de texto recuperan más evidencia. Es una explicación complementaria a la de "tamaño", no un efecto de la estructura.

## E2. Desajuste de vocabulario

La pregunta usa palabras distintas a las del texto que la responde.

- **F5, "¿Quién fue el último emperador azteca?"** El corpus dice *tlatoani*, *sobrino de Moctezuma* y *Cuauhtémoc*, casi nunca "emperador".
  - Las tres densas y la híbrida obtienen Recall 0.
  - El top-1 de la densa es la introducción biográfica de Hernán Cortés.
  - 6 de las 8 oraciones de evidencia no las recupera ninguna configuración. Por ejemplo: "el último, su sobrino Cuauhtémoc".
- **F2, "¿Quién dio el Grito de Independencia?"** El corpus dice *grito de Dolores*.
  - Los párrafos se van a la Independencia en general (Plan de Iguala, Congreso de Anáhuac) y obtienen Recall 0, incluso con el mismo presupuesto de contexto.
  - BM25 con lemas sí acierta (0.33): *grito* es un término poco frecuente (idf 3.66) y ancla la búsqueda.
- **T1, "¿Quién es el presidente actual?"** La evidencia dice *presidenta* (aparece en 1 chunk, idf 6.79) y *Claudia Sheinbaum*.
  - La léxica no la encuentra.
  - Los chunks chicos densos sí (párrafos y ventana 64), porque relacionan *elecciones presidenciales* con la pregunta.

**Lectura:** el modelo denso no resuelve sinónimos históricos como *emperador* y *tlatoani*. La léxica falla cuando falta la palabra exacta, y la lematización no ayuda si el cambio es de palabra y no de flexión.

## E3. Tema sin respuesta (BM25)

**C1, "causas de la Revolución Mexicana"**: BM25 simple y con lemas obtienen Recall 0.
- Su top-3 son chunks del artículo *Revolución mexicana* sobre las adelitas, las cifras de muertos y los museos.
- *revolución* y *mexicana* aparecen muchas veces en esos chunks y dominan el puntaje.
- *causas* tiene idf alta (4.18), pero las oraciones de evidencia **describen** las causas sin usar esa palabra: reelección, Plan de San Luis, desigualdad agraria.

**C4, "¿Por qué terminó el Porfiriato?"**: BM25 simple también obtiene Recall 0. Trae chunks del Porfiriato, la Revolución y Juárez, pero ninguno con las causas del final.

**Lectura:** en preguntas causales, la léxica encuentra el **tema** pero no la **relación** que se pregunta. Es el caso que H3 anticipaba para la densa. La densa y la híbrida sí recuperan una oración de evidencia en C1.

## E4. Desbalance en preguntas comparativas

Una comparación necesita las dos entidades. Chunks del top-5 tomados del artículo de cada una:

| | Densa | Párrafos | Ventana 64 | BM25 | BM25 lemas | Híbrida |
|---|---|---|---|---|---|---|
| V1 mayas / olmecas | 3 / **0** | 4 / **0** | 3 / **0** | 1 / 3 | 0 / 1 | 1 / 2 |
| V2 Villa / Zapata | 1 / 2 | 2 / 1 | 2 / 1 | **0** / 2 | **0** / 3 | **0** / 3 |

- **Las densas no traen nada olmeca en V1.** La civilización maya tiene un artículo más largo y la consulta queda más cerca de él.
- **BM25 se inclina por el término menos frecuente.**
  - *olmecas* aparece en 14 chunks (idf 4.52) y *mayas* en 111 (idf 2.48), así que BM25 favorece lo olmeca.
  - *villa* aparece en 146 chunks (idf 2.21), porque también es sustantivo común y nombre de lugar ("Villa de…"). *zapata* aparece en 59 (idf 3.11). Por eso BM25 y la híbrida no traen nada de Pancho Villa.

**Lectura:** con 5 resultados y una sola consulta, ninguna configuración garantiza cubrir las dos entidades. Las densas y las léxicas se sesgan en direcciones opuestas: hacia el artículo más largo y hacia el término más raro, respectivamente.

## E5. Evidencia dispersa

- La evidencia de una pregunta está repartida en una **mediana de 4 artículos**.
- **81 de 167 oraciones de evidencia (49 %) no las recupera ninguna** de las seis configuraciones. Solo 14 de esas 81 están en artículos que ninguna configuración tocó. El resto está en el artículo correcto, pero en otra parte.
- Casos típicos:
  - La caída del Imperio Azteca (C2) explicada en el artículo *Moctezuma II*: 6 de 7 oraciones sin recuperar.
  - El fin del Porfiriato (C4) en el artículo *Emiliano Zapata*.
  - La sucesión de tlatoanis (F5) en *Conquista de México*.
- En la relacional R1 la anotación incluyó consecuencias indirectas, como las Leyes de Reforma en 1867 o en el Porfiriato. Ningún método las recupera, y son las mismas oraciones en las que la re-anotación no coincidió (ver `consistencia.md`).

**Lectura:** con k = 5 el techo práctico es bajo. Las preguntas causales, comparativas y multi-hop necesitan más de 5 fragmentos o varias consultas.

## E6. Chunks partidos y duplicados

- **La ventana de 64 palabras corta oraciones.** Con el umbral de cobertura del 50 % no se nota. Si se exige la oración completa (100 %), la ventana pierde la ventaja que tenía y los párrafos no (`sensibilidad.md`).
- **El artículo duplicado** (*Independencia de México* = *Guerra de Independencia de México*) hace que un mismo texto ocupe dos lugares del top-5.
  - Lugares perdidos por cada 100: densa 8, párrafos 5, ventana 64 5, híbrida 5, BM25 2, BM25 lemas 1.
  - En F2 y R3 la densa entrega solo 3 fragmentos distintos.

## Complementariedad entre métodos

- La densa baseline y BM25 con lemas recuperan **casi siempre oraciones distintas**: 19 solo la densa, 30 solo lemas, 9 ambas.
- Si se eligiera la mejor configuración en cada pregunta, el Recall sería 0.33. La unión de las seis llega a 0.50.
- La híbrida actual fusiona la densa con **BM25 simple**, no con la versión lematizada, que es la léxica más fuerte (0.25) y la más complementaria.

## Implicaciones

| Patrón | Qué lo atacaría | Dónde |
|---|---|---|
| E1 truncado | Modelo de embeddings con más contexto; chunks del tamaño que lee el modelo; reranker que lea el chunk completo (el cross-encoder de la Config. 4 lee hasta 512 tokens) | Tesis, Config. 4 y prueba de embeddings |
| E2 vocabulario | Expansión de la consulta (sinónimos, reformulación con LLM) | Trabajo futuro |
| E3 tema sin respuesta | Fusión con la densa; reranking | Híbrida, Config. 4 |
| E4 comparativas | Descomponer la consulta, una búsqueda por entidad | Trabajo futuro, tesis |
| E5 dispersión | Más contexto (la Vista B lo muestra) o varias consultas | Tesis |
| E6 duplicados | Deduplicar el corpus antes de indexar | Tesis (corpus) |
| Complementariedad | Híbrida con BM25 lematizado | Experimento siguiente |

## Limitaciones de este análisis

- Los ejemplos son ilustrativos y se eligieron por ser los fallos más claros; no se muestrearon al azar.
- En E1 los chunks no son independientes (varios por pregunta y con traslape de 50 palabras), así que el valor de p es orientativo. El control con BM25 es la parte más sólida del argumento.
- Las explicaciones de E2 a E4 son interpretaciones que se apoyan en el top-5 y en las frecuencias. No son experimentos controlados.
- Se usa la anotación original. La re-anotación de C2 y R1 no cambia los patrones, pero sí qué oraciones cuentan en E5.
