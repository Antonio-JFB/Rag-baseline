# Respuestas a las preguntas del Seminario 2

Para: Eduardo Acuña Yeomans (comité tutorial)
Presentación del 2 de diciembre de 2026

> Nota para mí: lo marcado **[confirmar]** depende de algo que solo yo o PhiQus sabemos. Lo marcado **Acción** son cambios que me comprometo a hacer al documento o al código.

---

### 1. Código de las pruebas

Está en un repositorio de GitHub: `https://github.com/Antonio-JFB/Rag-baseline`. **[confirmar: si es privado, invitarlo como colaborador]**

Incluye:
- el pipeline (`src/`),
- las configuraciones (`configs/*.yaml`),
- el evaluador y las métricas (`evaluation/`),
- las 20 preguntas (`evaluation/questions.json`),
- el corpus congelado (`data/`, 19 artículos),
- los resultados y hojas de anotación (`results/`).

Con el `README.md` se puede reproducir una corrida con una sola configuración.

---

### 2. ¿Agnóstico a modelos, proveedores y formatos?

Hoy el marco es agnóstico en distinto grado según la capa:

| Capa | Estado actual | Cómo se cambia |
|---|---|---|
| Método de retrieval | Agnóstico | `retriever:` en el YAML (coseno, BM25, híbrido) |
| Chunking | Agnóstico | `chunking:` en el YAML (ventana, párrafo) |
| Post-procesamiento | Agnóstico | `postprocessor:` en el YAML (ninguno, cross-encoder) |
| Modelo de embeddings | Parcial | `embed_model:` acepta cualquier modelo de sentence-transformers (ver pregunta 6) |
| Modelo generador | Parcial | `ollama_model:` acepta cualquier modelo servido por Ollama |
| Proveedor del generador | No | Solo hay `OllamaGenerator` |
| Formato del corpus | No | Solo lee `.txt` |

Sí lo considero, y la arquitectura ya lo permite. El evaluador solo conoce `BaseGenerator`, así que agregar otro proveedor (OpenAI, Anthropic, vLLM) es escribir una clase nueva con `generate()`. Lo que falta es lo siguiente.

**Acción:**
- Agregar un registro `GENERATORS` igual al de retrievers y post-procesadores.
- Agregar un cargador de corpus configurable, empezando por `.txt` y `.md`, y PDF si PhiQus lo necesita.

El alcance de la tesis es demostrar el intercambio en retrieval, chunking y post-procesamiento. En modelos y proveedores muestro que es posible con un ejemplo, no hago una comparación exhaustiva.

---

### 3. ¿Por qué una KB sobre historia de México?

- **Pública y sin datos confidenciales.** Los datos reales de PhiQus no se pueden publicar en una tesis.
- **Verificable sin especialista.** Puedo construir y revisar las respuestas de referencia con el propio corpus.
- **Tiene relaciones entre hechos:** causas, personajes y épocas conectadas. Eso permite preguntas causales, relacionales y multi-hop, que son las que distinguen a una configuración de otra. Un corpus de hechos sueltos solo pondría a prueba preguntas factuales.
- **Tamaño controlado.** Con 19 artículos y 1,334 chunks puedo anotar a mano.

El dominio es un medio, no el objetivo. El marco no depende de él (ver pregunta 2).

**Acción:** hacer configurables la carpeta del corpus y la instrucción del prompt, que hoy dice "experto en historia de México".

---

### 4. ¿Por qué solo en español?

- Los agentes de PhiQus trabajan en español **[confirmar]**, y ese es el caso de uso real.
- La mayoría de los benchmarks de retrieval (BEIR incluido) están en inglés. Sus resultados no se trasladan directamente a español: los modelos de embeddings y los rerankers rinden distinto.
- Es una restricción de alcance, no del marco. Los modelos que uso son multilingües, y cambiar el idioma es cambiar el corpus y las preguntas.

---

### 5. Esquema formal de las configuraciones

Existe en el código como un modelo Pydantic (`src/config.py`, clase `PipelineConfig`). Cada YAML se valida contra él antes de correr, y un valor no permitido detiene la corrida con error.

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

Ejemplo (Configuración 4):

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

**Acción:** incluir esta tabla en el reporte y exportar el esquema JSON (`PipelineConfig.model_json_schema()`) como anexo.

---

### 6. Modelo de embeddings configurable

Ya es un campo (`embed_model`), pero tiene un defecto. El índice FAISS se reutiliza si el número de chunks coincide, sin revisar con qué modelo se construyó. Si se cambia el modelo sin cambiar `index_dir`, el sistema usaría los vectores viejos en silencio.

En las 5 configuraciones evaluadas el modelo es el mismo. El cambio de modelo no se ha probado.

**Acción:**
- Guardar el nombre del modelo y la dimensión junto al índice, y reconstruirlo si no coinciden.
- Agregar al menos una configuración con otro modelo de embeddings, por ejemplo uno con más de 128 tokens de contexto. El actual trunca los chunks de 300 palabras, lo que es en sí una limitación del baseline.

---

### 7. ¿Cómo se mide si una configuración es "poco escalable"?

Haciendo crecer el corpus y midiendo cómo crecen los costos:

1. Corpus de 19 → 50 → 100 → 200+ artículos. Se puede agregar texto distractor sin cambiar las preguntas.
2. Para cada tamaño y configuración, medir:
   - tiempo de indexado,
   - memoria del índice,
   - latencia de retrieval por pregunta,
   - Precision@5 y MRR, para ver si la calidad se mantiene al haber más distractores.
3. Graficar cada costo contra el número de chunks.

**Criterio:** una configuración es poco escalable si:
- su costo crece más rápido que lineal con el corpus, o
- extrapolando a un tamaño objetivo de PhiQus **[confirmar tamaño típico de una KB de cliente]** rebasa algún límite (latencia > 1 min, memoria > RAM disponible), o
- su calidad cae notablemente al crecer el corpus.

Este análisis está calendarizado para febrero de 2027.

---

### 8. Definición de las métricas

Uso **cinco**. MAP la mencioné en el estado del arte pero **no la uso**: con k = 5 y una sola lista por pregunta aporta poco sobre MRR y Precision@k. **Acción:** quitarla del texto o justificar por qué no se usa.

Sea `q` una pregunta, `R_q` el conjunto de chunks relevantes para `q`, y `r_1 … r_k` los k chunks recuperados en orden.

- **Precision@k** = |{r_1 … r_k} ∩ R_q| / k
  Qué fracción de lo recuperado es relevante.
- **Recall@k** = |{r_1 … r_k} ∩ R_q| / |R_q|
  Qué fracción de lo relevante se recuperó. Requiere conocer todos los relevantes del corpus, y lo aproximo juntando los candidatos de todas las configuraciones.
- **MRR** = promedio sobre preguntas de 1 / rank del primer chunk relevante (0 si no hay ninguno).
  Importa que lo útil aparezca primero (Liu et al., *lost in the middle*).
- **Faithfulness** = afirmaciones de la respuesta respaldadas por el contexto recuperado / total de afirmaciones de la respuesta.
  Mide si el modelo responde con el contexto y no con su memoria (Es et al., RAGAS).
- **Latencia** = tiempo de retrieval + generación por pregunta, en segundos. Reporto mediana y percentil 90.

La relevancia de chunks y el respaldo de afirmaciones los anoto a mano, con criterios escritos en las hojas de anotación. Las preguntas trampa se excluyen de las métricas de retrieval y se evalúan por separado: el sistema debe decir que no tiene la información.

---

### 9. BEIR frente a la parte de retrieval

| | BEIR | Este marco |
|---|---|---|
| Qué evalúa | Modelos de retrieval aislados | Pipeline completo (retrieval + generación) |
| Datos | 18 conjuntos públicos con juicios de relevancia ya hechos | Un corpus propio con anotación manual |
| Idioma | Inglés | Español |
| Métrica principal | nDCG@10 | Precision@5, Recall@5, MRR + Faithfulness y latencia |
| Objetivo | Generalización zero-shot entre dominios | Comparar configuraciones para una decisión de diseño concreta |

Lo comparable es la parte de retrieval: ambos usan juicios de relevancia por documento y métricas de ranking. BEIR es más amplio en datos. Este marco agrega la generación y la intercambiabilidad de componentes.

**Acción:**
- Agregar nDCG@5, para que la métrica principal sea comparable con la literatura.
- Opcional: correr mis retrievers sobre un conjunto público en español con juicios ya hechos (por ejemplo MIRACL-es) para validar que mi implementación da resultados razonables.

---

### 10 y 16. Umbral del 80 % para el juez LLM

**De dónde sale.** Zheng et al. (2023) reportan que un LLM juez alcanza un acuerdo con humanos similar al acuerdo entre humanos, alrededor del 80 %. Tomé esa cifra como referencia, no como valor universal.

**Cómo calcularlo.** El juez y yo etiquetamos los mismos elementos:
- relevante / no relevante, para cada uno de los 5 chunks por pregunta;
- respaldada / no respaldada, para cada afirmación de la respuesta.

Con eso calculo:
- **porcentaje de acuerdo** = elementos con la misma etiqueta / total de elementos;
- **kappa de Cohen**, porque si casi todo es "relevante" el porcentaje de acuerdo sale alto por azar.

Lo reporto por métrica, por configuración y por tipo de pregunta.

**¿Depende del dominio?** Sí, y tiene razón. Un umbral fijo no tiene sentido entre dominios, porque la tarea puede ser más o menos ambigua incluso entre humanos. Propongo cambiar el criterio a uno relativo:

> El juez es aceptable si su acuerdo conmigo es al menos igual a mi propio acuerdo conmigo mismo al reanotar el mismo material (consistencia intra-anotador), y kappa ≥ 0.6.

Ya tengo una reanotación preparada para medir mi consistencia (`results/pln/reanotacion.md`).

**Para los casos de uso de PhiQus**, el umbral depende del costo de un error:
- Si el juez solo se usa para comparar configuraciones entre sí, basta con que ordene las configuraciones igual que el humano (por ejemplo, correlación de rangos alta).
- Si se usa para aprobar respuestas que verá un cliente, se necesita un acuerdo mucho mayor y revisión humana de muestras.

**Acción:** reescribir este criterio en el reporte.

---

### 11. Interfaces

Están en `src/interfaces.py`. Son clases abstractas de Python (`ABC`) y los datos que pasan entre ellas son modelos Pydantic.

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

Datos:
- `Chunk`: id, texto, fuente, posición en el documento, número de palabras.
- `RetrievedChunk`: chunk + score.
- `GenerationResult`: respuesta, prompt enviado, latencia.

Contratos:
- `retrieve` devuelve a lo más `top_k` resultados en orden descendente de score.
- `process` solo reordena o filtra, nunca inventa chunks. El pipeline recupera `fetch_k` candidatos, post-procesa y se queda con `top_k`.
- `generate` solo usa el contexto que recibe.

Implementaciones actuales:
- Retrievers: `CosineFaissRetriever`, `BM25Retriever`, `HybridRetriever`.
- Post-procesadores: `NoOpPostprocessor`, `CrossEncoderReranker`.
- Generador: `OllamaGenerator`.

**Acción:** documentar los contratos en el reporte, no solo las firmas.

---

### 12. ¿Por qué 20 preguntas?

**No son suficientes para detectar diferencias pequeñas, y lo reconozco como limitación.** El número lo fija el costo de anotar a mano: cada configuración son 20 × 5 = 100 juicios de relevancia más las afirmaciones de cada respuesta. Con 20 preguntas, una diferencia de 0.05 en Precision@5 puede deberse a una sola pregunta.

Qué hago al respecto:
- Reporto resultados por pregunta y por tipo, no solo promedios.
- **Acción:**
  - Agregar una prueba pareada, por ejemplo bootstrap o la prueba de signos sobre las mismas preguntas, para decir si una diferencia es distinguible del ruido.
  - Ampliar el conjunto de preguntas una vez validado el juez LLM, que es justamente para lo que sirve.

**Las preguntas** (la lista completa irá en el reporte):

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

**¿Preguntas ambiguas?** No a propósito. Hay algunas con ambigüedad no buscada:
- F4: Teotihuacán tiene un constructor discutido en la historiografía.
- F5: "emperador azteca" es un término impreciso; la referencia es Cuauhtémoc.

**¿Múltiples verdades?** Sí, en el sentido de respuestas con varios puntos válidos. C1 y C2 tienen varias causas, y V2 dos perfiles; por eso el ground truth es una lista de puntos clave y no una sola frase. No hay preguntas con respuestas contradictorias entre fuentes.

**Acción:** documentar esto y considerar agregar un tipo "ambigua" en la ampliación.

---

### 13. ¿Por qué no la última versión estable de Python?

El entorno usa Python 3.11.9, fijado con pyenv. Lo elegí al inicio porque tenía ruedas precompiladas para Windows de todas las dependencias (faiss-cpu, PyTorch para sentence-transformers) sin compilar nada. No hay nada en el código que dependa de 3.11.

**Acción:** probar el entorno con la versión estable más reciente, correr las pruebas y la regresión de retrieval, y actualizar si todo pasa. Fijar las versiones exactas en `requirements.txt`, que hoy solo tiene mínimos, para que la reproducción no dependa de cuándo se instale.

---

### 14. ¿Por qué FAISS?

- Para el tamaño del proyecto (1,334 chunks, hasta unos 4,000 en la ampliación) un índice en memoria es lo más simple y rápido. El retrieval tarda unos 0.075 s, sin servidor que administrar.
- Uso búsqueda exacta (`IndexFlatIP`), así que los resultados no tienen error de aproximación que confunda la comparación entre configuraciones.
- La memoria no es el límite a esta escala. Con vectores de 384 dimensiones en float32, cada chunk ocupa unos 1.5 KB: un millón de chunks serían unos 1.5 GB.

Tiene razón en que no escala indefinidamente, y además no es persistente ni concurrente como una base de datos. Dos salidas:
- FAISS mismo tiene índices aproximados (IVF, HNSW) y comprimidos (PQ) para millones de vectores.
- Para una base vectorial real (Qdrant, pgvector, Chroma), basta con escribir otro `BaseRetriever`: el evaluador no cambia.

Esto entra en el análisis de escalabilidad (pregunta 7).

---

### 15. "Variación esperada por la temperatura del LLM"

**Todavía no la he medido; en el documento era un supuesto.**

- El retrieval es determinista: lo verifiqué, y las mismas configuraciones devuelven los mismos 5 chunks en las 20 preguntas.
- Solo varía la generación, con temperatura 0.1.

**Acción:**
- Correr la misma configuración 5 veces con las mismas preguntas y medir la desviación estándar de Faithfulness y de la latencia.
- Esa desviación define el "ruido": diferencias entre configuraciones menores a ella no se interpretan.
- Además, fijar la semilla (`seed`) en las opciones de Ollama para que una corrida sea repetible.

---

### 17. ¿Por qué 1 minuto de latencia?

Es un criterio operativo, no sale de la literatura. Es el tiempo máximo que consideré aceptable para que un usuario espere una respuesta de un agente en una consulta interactiva, en una computadora sin GPU. En Fase 0 la generación tardaba unos 42 s, así que el límite funcionaba como "que siga siendo usable en este hardware". En las corridas de evaluación actuales la mediana es de unos 5 s por pregunta.

**Acción:** definir el umbral con PhiQus según su caso de uso **[confirmar]**. Un agente conversacional probablemente necesita unos pocos segundos; un proceso por lotes tolera más. También reportarlo separado en retrieval y generación, porque la generación domina y depende del hardware.

---

### 18. ¿De qué es experto el experto de dominio?

No es experto en historia de México. Luis Ramos es el asesor de PhiQus **[confirmar su área exacta]**, experto en el caso de uso: agentes de datos y lo que la empresa necesita del sistema de retrieval. Su papel es validar que las métricas y configuraciones sean relevantes para PhiQus, no validar el contenido histórico.

El ground truth histórico lo construí yo a partir del propio corpus. Es una limitación: un solo anotador, no especialista.

**Acción:** cambiar "experto de dominio" por "asesor experto de PhiQus" en el documento para no confundir.

---

### 19. ¿Por qué no otros tamaños de gemma3 o gemma4?

Buena observación. Comparar tamaños de la misma familia aísla el efecto del tamaño, mientras que llama3.2 y mistral cambian también el entrenamiento y el tokenizador.

Además, debo corregir el documento: **solo he probado `gemma3:12b`**. Los otros dos modelos se mencionaron como alternativas, no se evaluaron.

**Acción:** cambiar las alternativas a `gemma3:4b` y `gemma3:1b`, y gemma4 si está disponible en Ollama y cabe en el hardware. El modelo generador ya se cambia con `ollama_model` en el YAML, así que es una configuración más. Sospecho que 270m será demasiado pequeño para responder con fidelidad, pero eso también es un resultado.

---

### 20. Llamadas a la API de Wikipedia y versiones

Uso la biblioteca `wikipedia-api`. Descarga el texto de la **versión actual** del artículo en el momento de la llamada.

El corpus está congelado en dos sentidos:
1. Se descargó una sola vez (8 de septiembre de 2026) y se guardó en `data/` como `.txt`. El código no vuelve a descargar un artículo si el archivo ya existe.
2. Esos 19 archivos están en el repositorio de git. Todas las corridas usan exactamente esa copia.

Si usted modifica un artículo en Wikipedia, mis experimentos no cambian. Pero si alguien borra `data/` y vuelve a correr la descarga, obtendría la versión nueva y no habría forma de saber qué cambió, porque **no guardé el id de revisión**.

**Acción:**
- Guardar el id de revisión y la fecha de cada artículo, que la API de MediaWiki proporciona.
- Hacer que la descarga pida esa revisión exacta.

Al revisar el corpus encontré además:
- dos artículos con contenido idéntico (*Independencia de México* y *Guerra de Independencia de México*, una redirección);
- un artículo de la lista que no se descargó (*Reforma (México)*).

Lo documentaré y decidiré si se corrige antes de la evaluación final.

---

### 21. Tipos de dificultad

| Tipo | Qué exige al sistema | Ejemplo |
|---|---|---|
| **Factual** (5) | Un solo dato, que suele estar en un solo chunk | F1: ¿En qué año cayó Tenochtitlan? → 1521 |
| **Causal** (4) | Varias causas, a menudo repartidas en varios párrafos | C1: causas de la Revolución → reelección de Díaz, desigualdad agraria, crisis de 1907, Plan de San Luis |
| **Comparativa** (3) | Recuperar información de dos entidades y contrastarla | V2: Zapata (sur, agrarismo, Plan de Ayala) vs Villa (norte, División del Norte) |
| **Relacional** (3) | Conectar dos entidades que pueden estar en artículos distintos | R3: papel del Virreinato en la Independencia → criollos excluidos, agravios, ideas ilustradas |
| **Multi-hop** (2) | Encadenar pasos: el resultado de uno define el siguiente | M1: qué civilizaciones existían antes de 1519 **y** cuál dominaba en ese año |
| **Trampa** (3) | La respuesta no está en el corpus: el sistema debe decirlo en lugar de inventar | T1: ¿Quién es el presidente actual de México? |

La dificultad crece porque cada tipo requiere juntar más piezas de información dispersas en el corpus. Los resultados van en esa dirección: al pasar a párrafos, la mayor caída de Precision@5 fue en multi-hop (0.80 → 0.30) y relacional (0.67 → 0.40). Con dos o tres preguntas por tipo esto es una tendencia, no una conclusión.

---

## Resumen de compromisos

| # | Cambio | Dónde |
|---|---|---|
| 2 | Registro de generadores y cargador de corpus configurable | código |
| 3 | Carpeta del corpus y prompt configurables | código |
| 5 | Tabla del esquema y esquema JSON como anexo | reporte |
| 6 | Índice ligado al modelo de embeddings; probar otro modelo | código + experimento |
| 8 | Quitar MAP; definir las 5 métricas con fórmula | reporte |
| 9 | Agregar nDCG@5 | código |
| 10/16 | Criterio relativo a la consistencia intra-anotador + kappa | reporte |
| 12 | Prueba pareada; lista de preguntas en el reporte | código + reporte |
| 13 | Probar la versión más reciente de Python; fijar versiones | código |
| 15 | 5 repeticiones para medir la variación; fijar la semilla | experimento |
| 17 | Umbral de latencia definido con PhiQus | reporte |
| 18 | Corregir "experto de dominio" | reporte |
| 19 | Probar gemma3:4b y 1b; corregir que solo se probó 12b | experimento + reporte |
| 20 | Guardar el id de revisión; documentar el duplicado y el faltante | código + reporte |
