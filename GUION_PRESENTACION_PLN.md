# Guion: presentación del proyecto de PLN

Unos 12 minutos. Pon la página en pantalla completa (F11) y avanza con la flecha →. Entre corchetes, qué señalar en pantalla.

## Portada · 20 s
"Buenas. Mi proyecto compara dos formas de buscar información en español: la búsqueda por palabras, con BM25, y la búsqueda por significado, con embeddings. También medí qué pasa al lematizar y al cambiar cómo se parte el texto."

## 1 Problema · 1 min
"En un sistema RAG, el modelo solo responde bien si le llega la evidencia correcta, así que lo primero es buscar bien. Casi todo lo que se ha comparado está en inglés, y en español hay dos problemas.

El primero es la morfología: para BM25, *mexicana*, *mexicanos* y *mexicano* son tres palabras distintas. El segundo es la longitud: el modelo de embeddings que uso lee 128 tokens y tira el resto. Por eso la forma de partir el texto puede importar tanto como el método.

[Figura 1] En este proyecto evalúo solo este paso, la recuperación: qué fragmentos le llegan al modelo. La generación queda para la tesis."

## 2 Hipótesis · 1 min
"Fijé tres hipótesis antes de ver resultados.
- H1: lematizar ayuda a BM25.
- H2 es la importante. Partir por párrafos podría ayudar por respetar la estructura del texto o solo porque los fragmentos son más chicos. Para separarlo agregué un control: una ventana de 64 palabras, del mismo tamaño que un párrafo, que corta sin respetar nada.
  [Figura 2] Del baseline a la ventana cambia solo el tamaño; de la ventana a los párrafos cambia la estructura. Si sumo los dos pasos, tengo el efecto total.
- H3: BM25 gana cuando la pregunta usa las mismas palabras que el texto."

## 3 Diseño · 1 min
"El corpus son 18 artículos de Wikipedia sobre historia de México, unas 300 mil palabras. Hice 20 preguntas de cinco tipos: factuales, causales, comparativas, relacionales y multi-hop; 3 de ellas son trampa, sin respuesta en el corpus [Figura 3].

[Figura 4] Son seis configuraciones y cada una cambia una sola cosa respecto al baseline: hacia la derecha cambia cómo parto el texto, hacia abajo la representación. [Tabla 1] Fíjense en la columna de 128 tokens: en el baseline, el 100 % de los fragmentos son más largos de lo que el modelo lee. Ahí empieza una de las historias de esta presentación."

## 4 Evaluación · 3 min
"Esta es la parte metodológica clave. Si yo anotara '¿este fragmento es relevante?', la anotación dependería de cómo partí el texto, y no podría comparar formas de partirlo. Por eso anoté oraciones: [Figura 5a] de 741 oraciones candidatas, 168 son evidencia. [Figura 5b] Una oración cuenta como recuperada si un fragmento contiene al menos la mitad de sus palabras. Cada configuración se califica según cuántas de esas oraciones cubre. Esa es la métrica principal, el Recall de evidencia.

[Figura 6] Para que se vea cómo funciona, un ejemplo real: '¿Quién fue el último emperador azteca?'. Tiene 8 oraciones de evidencia en cuatro artículos. Cada fila es una configuración y cada casilla uno de sus 5 fragmentos.
- Las tres densas sacan cero. El primer resultado de las tres es la biografía de Hernán Cortés, porque el texto casi nunca dice 'emperador': dice *tlatoani* y *Cuauhtémoc*.
- Las dos BM25 encuentran un fragmento, el dorado, porque ahí sí aparece la palabra 'emperador'. Cubre 2 de las 8 oraciones: Recall de 0.25.
- La híbrida, que junta densa y BM25, pierde ese fragmento al fusionar.
- Y nadie llega al artículo de la Conquista de México, donde están 3 de las 8 oraciones.
Así se calcula el Recall para cada pregunta, y luego se promedia.

[Figura 7] Pero hay un problema. Si a todas les pido 5 resultados, cinco fragmentos de 300 palabras son 1,450 palabras, y cinco párrafos son 320. Los chicos reciben cuatro veces y media menos texto. Por eso hay dos vistas: la A, con 5 resultados, que es el protocolo de la tesis, y la B, donde todas reciben la misma cantidad de texto."

## 5 Resultados · 1.5 min
"[Figura 8] Los círculos son la Vista A. Con 5 resultados gana BM25 con lemas, con 0.25, y los fragmentos chicos quedan abajo.

Los rombos son la Vista B. Con la misma cantidad de texto, los párrafos suben a 0.32 y la ventana a 0.30, los más altos de todos.

Los valores absolutos son bajos porque cada pregunta tiene unas 10 oraciones de evidencia y se entrega poco texto; lo que importa es la comparación. [Figura 9] Y tiene un costo: para igualar el texto, los fragmentos chicos entregan 22 resultados en lugar de 5. El Recall se duplica, pero la precisión cae a la mitad."

## 6 Contrastes · 1.5 min
"[Figura 10] Cada fila es una comparación entre dos configuraciones. Si el intervalo cruza la línea de cero, no hay diferencia clara. Las marcas rellenas son las que sobreviven a la corrección de Holm.

- Solo dos sobreviven: párrafos contra baseline y ventana contra baseline, y solo en la Vista B. Eso confirma H2.
- [Figura 11] Párrafos contra ventana no se distingue de cero, así que el tamaño basta para explicar el efecto: casi todo pasa en la flecha verde del tamaño. Lo digo con cuidado: no detecté un efecto de la estructura, pero el intervalo no lo descarta.
- H1, lematizar, va en la dirección esperada, pero con 17 preguntas no alcanza.
- H3 no se sostiene: léxica y densa empatan."

## 7 Por tipo de pregunta · 30 s
"[Tabla 3, el mapa de calor] Ningún método gana en todo. Lemas gana en factuales y relacionales, la híbrida en causales y comparativas. Con 2 a 5 preguntas por tipo, esto es ilustrativo."

## 8 Análisis de errores · 2.5 min
"Esta es la parte que más me gustó, porque explica el porqué.

[Barra azul] El modelo lee 128 tokens, que en un fragmento de 300 palabras son las primeras 84. Lo demás no entra al vector.

[Figura 12] Para comprobarlo tomé todos los fragmentos que contienen evidencia y los separé según dónde está esa evidencia. Si está en la parte que el modelo lee, la densa recupera el 28 %; si está después, el 8 %. BM25, que lee el fragmento completo, no cambia: 12 contra 13 %. Así que no es que la evidencia al inicio sea más fácil; es que el modelo no ve el resto. Y el 63 % de los fragmentos con evidencia la tienen en la parte que no se lee. Eso explica por qué los fragmentos chicos ganan: caben completos en el modelo.

Otros patrones, rápido:
- Vocabulario: la pregunta dice *emperador azteca* y el texto dice *tlatoani*, y la densa no los relaciona.
- BM25 encuentra el tema y se pierde la respuesta: en 'causas de la Revolución' trae fragmentos sobre los museos y las adelitas, porque ahí se repite 'revolución mexicana'.
- [Tabla 4] En las comparaciones llega una sola entidad: las densas no traen nada de los olmecas, y BM25 nada de Pancho Villa, porque 'villa' es una palabra muy común.
- [Figura 13] Casi la mitad de la evidencia no la encuentra ningún método, y casi siempre está en el artículo correcto pero en otra sección.

[Figura 14] Y lo último: la densa y BM25 con lemas encuentran oraciones distintas; solo 9 las encuentran ambas. Si juntara lo que recuperan las seis configuraciones, el Recall llegaría a 0.50, el doble de la mejor."

## 9 Robustez · 1 min
"¿Qué tanto confiar en esto?
- [Figura 15] Re-anoté a ciegas tres preguntas y obtuve una kappa de 0.54, un acuerdo moderado: perfecto en la factual y bajo en las abiertas, donde es difícil decidir qué cuenta como causa. Recalculé todo con la re-anotación y ninguna conclusión cambia.
- [Figura 16] Si exijo que el fragmento contenga la oración completa, la ventana pierde su ventaja y los párrafos no. Ahí sí empieza a aparecer la estructura.
- Empecé con una métrica automática y la descarté porque solo correlacionaba 0.39 con mi anotación y daba el resultado de H2 al revés."

## 10 Conclusiones · 1 min
"Me llevo tres cosas para la tesis:
1. Comparar segmentaciones con la misma cantidad de texto; si no, se confunde cómo partes con cuánto entregas.
2. El fragmento tiene que caber en el modelo.
3. Léxica y densa empatan pero fallan en lugares distintos, así que conviene fusionarlas mejor.

[Tabla 5] Lo siguiente es probar un reranker que lee 512 tokens, que ya está implementado en la tesis, y una híbrida con BM25 lematizado. Gracias."

## Preguntas probables
- **¿Por qué solo 17 preguntas?** Anotar por oración es caro: revisé 741 oraciones. Con 17 solo se detectan efectos grandes, y lo pongo en limitaciones. En la tesis la idea es validar un juez automático contra esta anotación y escalar con él.
- **¿Por qué ese modelo de embeddings?** Es multilingüe, ligero y corre sin GPU. El truncado es una limitación suya; probar uno con más contexto es trabajo siguiente.
- **¿Por qué la híbrida no ganó?** Fusiona la densa con BM25 simple. La versión con lemas es la más complementaria con la densa y es lo siguiente que voy a probar.
- **¿Una kappa de 0.54 no es baja?** Es moderada, y el desacuerdo está en las preguntas abiertas. Lo importante es que no cambia ninguna conclusión.
- **¿Por qué no usar más resultados en vez de la Vista B?** La Vista B es justamente eso: dar más resultados a los fragmentos chicos hasta igualar la cantidad de texto.
