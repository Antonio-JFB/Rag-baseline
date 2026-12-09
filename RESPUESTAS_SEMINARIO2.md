# Respuestas a las preguntas del Seminario 2

Para: Eduardo Acuña Yeomans (comité tutorial)
Presentación del 2 de diciembre de 2026

---

### 1. Código de las pruebas

El código está en GitHub: `https://github.com/Antonio-JFB/Rag-baseline` [confirmar: si es privado, invitarlo como colaborador].

En el repositorio está todo lo necesario para repetir los experimentos: el pipeline en `src/`, las configuraciones en `configs/*.yaml`, el evaluador y las métricas en `evaluation/`, las 20 preguntas en `evaluation/questions.json`, el corpus congelado de 19 artículos en `data/` y los resultados con sus hojas de anotación en `results/`. Siguiendo el `README.md` se puede reproducir una corrida con una sola configuración.

---

### 2. ¿Agnóstico a modelos, proveedores y formatos?

En parte. Depende de la capa:

| Capa | Estado actual | Cómo se cambia |
|---|---|---|
| Método de retrieval | Agnóstico | `retriever:` en el YAML (coseno, BM25, híbrido) |
| Chunking | Agnóstico | `chunking:` en el YAML (ventana, párrafo) |
| Post-procesamiento | Agnóstico | `postprocessor:` en el YAML (ninguno, cross-encoder) |
| Modelo de embeddings | Parcial | `embed_model:` acepta cualquier modelo de sentence-transformers (ver pregunta 6) |
| Modelo generador | Parcial | `ollama_model:` acepta cualquier modelo servido por Ollama |
| Proveedor del generador | No | Solo hay `OllamaGenerator` |
| Formato del corpus | No | Solo lee `.txt` |

Sí lo tengo contemplado, y la arquitectura lo permite. El evaluador solo conoce la clase `BaseGenerator`, así que para agregar otro proveedor (OpenAI, Anthropic, vLLM) basta con escribir una clase nueva que implemente `generate()`. Lo que me falta es un registro de generadores como el que ya tienen los retrievers y los post-procesadores, y un cargador de corpus que acepte otros formatos. Empezaría con `.txt` y `.md`, y agregaría PDF si PhiQus lo necesita.

Para el alcance de la tesis, lo que quiero demostrar es el intercambio en retrieval, chunking y post-procesamiento. En modelos y proveedores me limito a mostrar con un ejemplo que se puede hacer, sin una comparación exhaustiva.

---

### 3. ¿Por qué una KB sobre historia de México?

La razón principal es que los datos reales de PhiQus no se pueden publicar en una tesis, así que necesitaba un corpus público y sin información confidencial. Elegí historia de México por otras razones prácticas. Puedo construir y revisar las respuestas de referencia yo mismo con el propio corpus, sin depender de un especialista. Además, es un tema con muchas relaciones entre hechos (causas, personajes, épocas), y eso me permite hacer preguntas causales, relacionales y multi-hop. Son justamente esas preguntas las que separan a una configuración de otra; con un corpus de datos sueltos solo podría evaluar preguntas factuales. Por último, con 19 artículos y 1,334 chunks el tamaño todavía me permite anotar a mano.

El marco no depende de este dominio (ver pregunta 2). Lo único que hoy lo amarra es que la carpeta del corpus está fija y que el prompt dice "experto en historia de México".

---

### 4. ¿Por qué solo en español?

Porque los agentes de PhiQus trabajan en español [confirmar] y ese es el caso de uso real. Además, la mayoría de los benchmarks de retrieval, BEIR incluido, están en inglés, y sus resultados no se pueden trasladar tal cual al español porque los modelos de embeddings y los rerankers no rinden igual en los dos idiomas.

Es una decisión de alcance, no una limitación del marco. Los modelos que uso son multilingües, y para cambiar de idioma bastaría con cambiar el corpus y las preguntas.

---

### 5. Esquema formal de las configuraciones

Sí existe. Está en el código como un modelo Pydantic (`src/config.py`, clase `PipelineConfig`). Antes de correr, cada YAML se valida contra ese modelo, y si algún valor no es válido la corrida se detiene con un error.

| Campo | Tipo / valores | Por omisión |
|---|---|---|
| `nombre` | texto | — |
| `retriever` | `cosine` \| `bm25` \| `hybrid` | — |
| `embed_model` | nombre de modelo sentence-transformers | `paraphrase-multilingual-MiniLM-L12-v2` |
| `top_k` | entero | 5 |
| `chunking` | `sliding_window` \| `paragraph` | `sliding_window` |
| `chunk_size`, `chunk_overlap` | entero (palabras) | 300, 50 |
| `chunk_max_words` | entero (párrafos) | 85 |
| `lexical_preprocessing` | `none` \| `lemma_stopwords` | `none` |
| `rrf_k`, `dense_weight`, `lexical_weight`, `fusion_depth` | parámetros de la fusión híbrida | 60, 0.5, 0.5, 20 |
| `postprocessor` | `none` \| `cross_encoder` | `none` |
| `rerank_model`, `rerank_max_length` | modelo y longitud del cross-encoder | `mmarco-mMiniLMv2-L12-H384-v1`, 512 |
| `fetch_k` | candidatos antes de reordenar | igual a `top_k` |
| `ollama_model`, `ollama_url` | modelo generador | `gemma3:12b` |
| `index_dir` | carpeta del índice | la del baseline |

Por ejemplo, la Configuración 4 se ve así:

```yaml
nombre: "Cosine + reranking con cross-encoder"
retriever: cosine
embed_model: paraphrase-multilingual-MiniLM-L12-v2
top_k: 5
chunk_size: 300
chunk_overlap: 50
postprocessor: cross_encoder
rerank_model: cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
fetch_k: 20
ollama_model: gemma3:12b
```

---

### 6. Modelo de embeddings configurable

Ya es un campo (`embed_model`), pero al revisarlo encontré un problema. El índice FAISS se reutiliza siempre que el número de chunks coincida, sin verificar con qué modelo se construyó. Si alguien cambia el modelo pero no cambia `index_dir`, el sistema sigue usando los vectores viejos sin avisar. No me había afectado porque las 5 configuraciones que evalué usan el mismo modelo, pero eso también quiere decir que el cambio de modelo todavía no está probado.

---

### 7. ¿Cómo se mide si una configuración es "poco escalable"?

La idea es hacer crecer el corpus y ver cómo crecen los costos. Pasaría de 19 a 50, 100 y más de 200 artículos. Puedo agregar texto distractor sin cambiar las preguntas. Para cada tamaño y cada configuración mediría el tiempo de indexado, la memoria que ocupa el índice y la latencia de retrieval por pregunta, y también Precision@5 y MRR para ver si la calidad se sostiene cuando hay más distractores. Después graficaría cada costo contra el número de chunks.

Consideraría poco escalable una configuración en tres casos:
- si su costo crece más rápido que lineal con el tamaño del corpus;
- si, al extrapolar a un tamaño típico de una KB de cliente de PhiQus [confirmar tamaño], rebasa algún límite práctico, como más de un minuto de latencia o más memoria de la disponible;
- si su calidad cae de forma notable al crecer el corpus.

Tengo este análisis programado para febrero de 2027.

---

### 8. Definición de las métricas

Uso cinco métricas. MAP aparece en el estado del arte pero no la uso: con k = 5 y una sola lista por pregunta, aporta muy poco que no den ya MRR y Precision@k. Tengo que quitarla del texto o explicar por qué la descarto.

Sea `q` una pregunta, `R_q` el conjunto de chunks relevantes para `q`, y `r_1 … r_k` los k chunks recuperados en orden.

- **Precision@k** = |{r_1 … r_k} ∩ R_q| / k. Es la fracción de lo recuperado que es relevante.
- **Recall@k** = |{r_1 … r_k} ∩ R_q| / |R_q|. Es la fracción de lo relevante que se logró recuperar. En rigor exige conocer todos los chunks relevantes del corpus; lo aproximo juntando los candidatos que devuelven todas las configuraciones.
- **MRR**: el promedio sobre las preguntas de 1 / (posición del primer chunk relevante), o 0 si no aparece ninguno. Me interesa porque importa que lo útil salga arriba (Liu et al., *lost in the middle*).
- **Faithfulness**: afirmaciones de la respuesta que están respaldadas por el contexto recuperado, entre el total de afirmaciones. Sirve para saber si el modelo responde con el contexto o con lo que ya sabía (Es et al., RAGAS).
- **Latencia**: tiempo de retrieval más generación por pregunta, en segundos. Reporto la mediana y el percentil 90.

Tanto la relevancia de los chunks como el respaldo de las afirmaciones los anoto a mano, con criterios escritos en las hojas de anotación. Las preguntas trampa no entran en las métricas de retrieval; las evalúo aparte, y lo que se espera es que el sistema diga que no tiene la información.

---

### 9. BEIR frente a la parte de retrieval

| | BEIR | Este marco |
|---|---|---|
| Qué evalúa | Modelos de retrieval aislados | Pipeline completo (retrieval + generación) |
| Datos | 18 conjuntos públicos con juicios de relevancia ya hechos | Un corpus propio con anotación manual |
| Idioma | Inglés | Español |
| Métrica principal | nDCG@10 | Precision@5, Recall@5, MRR + Faithfulness y latencia |
| Objetivo | Generalización zero-shot entre dominios | Comparar configuraciones para una decisión de diseño concreta |

Lo que se puede comparar directamente es la parte de retrieval, porque los dos usan juicios de relevancia por documento y métricas de ranking. BEIR cubre muchos más datos. Lo que agrega mi marco es la generación y la posibilidad de intercambiar componentes.

---

### 10 y 16. Umbral del 80 % para el juez LLM

El 80 % lo tomé de Zheng et al. (2023). Ellos reportan que un LLM usado como juez coincide con los humanos más o menos lo mismo que los humanos coinciden entre sí, alrededor de ese porcentaje. Lo usé como referencia, pero no lo veo como un valor que aplique a cualquier tarea.

Para calcularlo, el juez y yo etiquetamos los mismos elementos: si cada uno de los 5 chunks por pregunta es relevante o no, y si cada afirmación de la respuesta está respaldada o no. Con eso saco el porcentaje de acuerdo (elementos con la misma etiqueta entre el total) y el kappa de Cohen. Necesito el kappa porque, si casi todo sale "relevante", el porcentaje de acuerdo queda alto solo por azar. Lo reporto por métrica, por configuración y por tipo de pregunta.

Sobre si depende del dominio, tiene razón. Hay tareas que son más ambiguas que otras incluso entre personas, así que un umbral fijo no se puede usar igual en todos los dominios. Por eso propongo cambiarlo por un criterio relativo:

> El juez es aceptable si su acuerdo conmigo es al menos igual a mi propio acuerdo conmigo mismo al reanotar el mismo material (consistencia intra-anotador), y kappa ≥ 0.6.

La reanotación para medir mi consistencia ya la tengo preparada (`results/pln/reanotacion.md`).

En los casos de uso de PhiQus el umbral depende de lo que cueste equivocarse. Si el juez solo sirve para comparar configuraciones entre sí, basta con que las ordene igual que un humano, es decir, con una correlación de rangos alta. Si se va a usar para aprobar respuestas que va a ver un cliente, hace falta mucho más acuerdo y revisar muestras a mano.

---

### 11. Interfaces

Están en `src/interfaces.py`. Son clases abstractas de Python (`ABC`), y los datos que se pasan entre ellas son modelos Pydantic.

```python
class BaseChunker(ABC):
    def chunk(self, texto: str, fuente: str) -> list[Chunk]

class BaseRetriever(ABC):
    def build_index(self, chunks: list[Chunk]) -> None
    def retrieve(self, query: str, top_k: int) -> list[RetrievedChunk]

class BasePostprocessor(ABC):
    def process(self, query: str, resultados: list[RetrievedChunk]) -> list[RetrievedChunk]

class BaseGenerator(ABC):
    def generate(self, query: str, resultados: list[RetrievedChunk]) -> GenerationResult
```

Un `Chunk` lleva id, texto, fuente, posición en el documento y número de palabras. Un `RetrievedChunk` es un chunk más su score, y un `GenerationResult` guarda la respuesta, el prompt que se envió y la latencia.

Además de las firmas, hay tres contratos que el pipeline da por hechos. `retrieve` regresa como máximo `top_k` resultados, ordenados de mayor a menor score. `process` solo puede reordenar o filtrar, nunca agregar chunks nuevos: el pipeline recupera `fetch_k` candidatos, los post-procesa y se queda con los `top_k` primeros. Y `generate` solo debe usar el contexto que recibe.

Por ahora están implementados tres retrievers (`CosineFaissRetriever`, `BM25Retriever`, `HybridRetriever`), dos post-procesadores (`NoOpPostprocessor`, `CrossEncoderReranker`) y un generador (`OllamaGenerator`).

---

### 12. ¿Por qué 20 preguntas?

Veinte preguntas no alcanzan para detectar diferencias pequeñas, y lo pongo como limitación. El número salió del costo de anotar a mano: cada configuración son 20 × 5 = 100 juicios de relevancia, más las afirmaciones de cada respuesta. Con este tamaño, una diferencia de 0.05 en Precision@5 puede venir de una sola pregunta.

Para no sobreinterpretar, reporto los resultados por pregunta y por tipo además de los promedios. Me falta agregar una prueba pareada sobre las mismas preguntas, como bootstrap o la prueba de signos, para saber si una diferencia se distingue del ruido. Y una vez que el juez LLM esté validado, la idea es usarlo justo para ampliar el conjunto de preguntas.

Estas son las preguntas (también irán completas en el reporte):

| Id | Tipo | Pregunta |
|---|---|---|
| F1 | factual | ¿En qué año cayó Tenochtitlan? |
| F2 | factual | ¿Quién dio el Grito de Independencia? |
| F3 | factual | ¿Cuándo comenzó el Porfiriato? |
| F4 | factual | ¿Qué civilización construyó Teotihuacán? |
| F5 | factual | ¿Quién fue el último emperador azteca? |
| C1 | causal | ¿Cuáles fueron las causas de la Revolución Mexicana? |
| C2 | causal | ¿Por qué cayó el Imperio Azteca? |
| C3 | causal | ¿Qué provocó la Guerra de Reforma? |
| C4 | causal | ¿Por qué terminó el Porfiriato? |
| V1 | comparativa | ¿En qué se diferencian los mayas y los olmecas? |
| V2 | comparativa | ¿Qué diferencias hay entre Zapata y Villa? |
| V3 | comparativa | ¿En qué se parecen el Virreinato y el Imperio Azteca? |
| R1 | relacional | ¿Qué relación tuvo Juárez con la Guerra de Reforma? |
| R2 | relacional | ¿Cómo se relacionan Hernán Cortés y Moctezuma II? |
| R3 | relacional | ¿Qué papel jugó el Virreinato en la Independencia? |
| M1 | multi-hop | ¿Qué civilizaciones existían antes de los españoles y cuál dominaba en 1519? |
| M2 | multi-hop | ¿Cómo influyeron las reformas de Juárez en la Revolución décadas después? |
| T1 | trampa | ¿Quién es el presidente actual de México? |
| T2 | trampa | ¿Cuál es el PIB actual de México? |
| T3 | trampa | ¿Qué equipos jugaron la final del fútbol mexicano en 2024? |

No incluí preguntas ambiguas a propósito, aunque al revisarlas hay dos que sí lo son un poco. En F4, quién construyó Teotihuacán sigue siendo un tema discutido entre historiadores. En F5, "emperador azteca" no es un término muy preciso; la respuesta de referencia es Cuauhtémoc.

Preguntas con varias respuestas válidas sí hay, en el sentido de que la respuesta tiene varios puntos. C1 y C2 tienen varias causas y V2 compara dos perfiles, por eso el ground truth de cada pregunta es una lista de puntos clave y no una sola frase. Lo que no hay son preguntas donde las fuentes se contradigan.

---

### 13. ¿Por qué no la última versión estable de Python?

El entorno está en Python 3.11.9, fijado con pyenv. Lo elegí al principio porque en esa versión había ruedas precompiladas para Windows de todas las dependencias (faiss-cpu y PyTorch para sentence-transformers) y no tenía que compilar nada. El código en sí no depende de nada específico de 3.11.

---

### 14. ¿Por qué FAISS?

Para este tamaño de proyecto (1,334 chunks, unos 4,000 cuando amplíe el corpus), un índice en memoria es lo más simple y rápido. El retrieval tarda alrededor de 0.075 s y no hay que administrar ningún servidor. Además uso búsqueda exacta (`IndexFlatIP`), así que no hay error de aproximación que ensucie la comparación entre configuraciones. La memoria tampoco es problema a esta escala: con vectores de 384 dimensiones en float32 cada chunk ocupa unos 1.5 KB, así que un millón de chunks serían unos 1.5 GB.

Tiene razón en que no escala indefinidamente, y además FAISS no es persistente ni maneja concurrencia como lo haría una base de datos. Hay dos caminos. El propio FAISS tiene índices aproximados (IVF, HNSW) y comprimidos (PQ) pensados para millones de vectores. Y si se necesita una base vectorial de verdad (Qdrant, pgvector, Chroma), basta con escribir otro `BaseRetriever` sin tocar el evaluador.

Esto lo voy a revisar dentro del análisis de escalabilidad (pregunta 7).

---

### 15. "Variación esperada por la temperatura del LLM"

Esto todavía no lo he medido; en el documento lo puse como supuesto. Lo que sí verifiqué es que el retrieval es determinista: con la misma configuración salen los mismos 5 chunks en las 20 preguntas. Lo único que varía es la generación, que corre con temperatura 0.1.

---

### 17. ¿Por qué 1 minuto de latencia?

Es un criterio operativo mío, no viene de la literatura. Lo pensé como el máximo que un usuario aguantaría esperando la respuesta de un agente en una consulta interactiva, corriendo en una computadora sin GPU. En la Fase 0 la generación tardaba unos 42 s, así que en la práctica el límite significaba "que siga siendo usable en este hardware". En las corridas de evaluación actuales la mediana anda en unos 5 s por pregunta.

---

### 18. ¿De qué es experto el experto de dominio?

No es experto en historia de México; ahí me expresé mal en el documento. Luis Ramos es el asesor de PhiQus [confirmar su área exacta] y conoce el caso de uso: los agentes de datos y lo que la empresa necesita del sistema de retrieval. Su papel es validar que las métricas y las configuraciones tengan sentido para PhiQus, no revisar el contenido histórico.

El ground truth histórico lo armé yo a partir del corpus, y lo reconozco como limitación: hay un solo anotador y no es especialista.

---

### 19. ¿Por qué no otros tamaños de gemma3 o gemma4?

Estoy de acuerdo con la sugerencia. Si comparo tamaños de la misma familia, aíslo el efecto del tamaño; con llama3.2 o mistral cambian también el entrenamiento y el tokenizador, y ya no sé a qué atribuir la diferencia.

Aprovecho para corregir algo del documento: el único modelo que he probado es `gemma3:12b`. Los otros dos los mencioné como alternativas, pero no los evalué.

---

### 20. Llamadas a la API de Wikipedia y versiones

Uso la biblioteca `wikipedia-api`, que descarga la versión vigente del artículo en el momento de la llamada.

El corpus está congelado de dos formas. Lo descargué una sola vez, el 8 de septiembre de 2026, y lo guardé en `data/` como archivos `.txt`; el código no vuelve a descargar un artículo si el archivo ya existe. Y esos 19 archivos están versionados en git, así que todas las corridas usan exactamente la misma copia.

Entonces, si usted modifica un artículo en Wikipedia, mis experimentos no cambian. El problema sería si alguien borra `data/` y vuelve a correr la descarga: obtendría la versión nueva y no habría forma de saber qué cambió, porque no guardé el id de revisión.

Revisando el corpus para contestar esto encontré otras dos cosas. Hay dos artículos con el mismo contenido (*Independencia de México* y *Guerra de Independencia de México*, que es una redirección), y uno de la lista nunca se descargó (*Reforma (México)*). Lo voy a documentar y decidir si lo corrijo antes de la evaluación final.

---

### 21. Tipos de dificultad

| Tipo | Qué exige al sistema | Ejemplo |
|---|---|---|
| Factual (5) | Un solo dato, que suele estar en un solo chunk | F1: ¿En qué año cayó Tenochtitlan? → 1521 |
| Causal (4) | Varias causas, a menudo repartidas en varios párrafos | C1: causas de la Revolución → reelección de Díaz, desigualdad agraria, crisis de 1907, Plan de San Luis |
| Comparativa (3) | Recuperar información de dos entidades y contrastarla | V2: Zapata (sur, agrarismo, Plan de Ayala) vs Villa (norte, División del Norte) |
| Relacional (3) | Conectar dos entidades que pueden estar en artículos distintos | R3: papel del Virreinato en la Independencia → criollos excluidos, agravios, ideas ilustradas |
| Multi-hop (2) | Encadenar pasos, donde el resultado de uno define el siguiente | M1: qué civilizaciones existían antes de 1519 y cuál dominaba en ese año |
| Trampa (3) | La respuesta no está en el corpus y el sistema debe decirlo en vez de inventar | T1: ¿Quién es el presidente actual de México? |

La dificultad sube conforme el tipo de pregunta obliga a juntar más piezas que están dispersas en el corpus. Los resultados apuntan en esa dirección: al cambiar a chunking por párrafos, donde más cayó Precision@5 fue en multi-hop (de 0.80 a 0.30) y en relacional (de 0.67 a 0.40). Con dos o tres preguntas por tipo, eso lo tomo como una tendencia y no como una conclusión.

