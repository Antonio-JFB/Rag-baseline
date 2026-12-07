> **Re-anotación a ciegas** para medir tu consistencia. Usa las mismas reglas y **no abras la hoja original** hasta terminar.

# Anotación de evidencia — experimento de PLN

**Qué se anota:** para cada pregunta, marca con `[x]` en la columna *Evidencia* las **oraciones** del corpus que
aportan información necesaria para contestarla. Esta anotación es **independiente de cómo se parta el texto en
chunks**: las métricas de las seis configuraciones se calculan después a partir de ella.

**Criterio (usa el mismo para todas las preguntas):**
1. Marca la oración si **por sí sola** (o con el dato que introduce) afirma algo de la respuesta: el dato pedido,
   una causa, una consecuencia, un elemento de la comparación, un eslabón de la relación. Una oración que solo
   *menciona el tema* sin aportar el dato **no** es evidencia.
2. Si la respuesta tiene varias partes (causalidad, comparativa, multihop), marca **todas** las oraciones que
   aportan una parte; no hace falta que una sola contenga todo.
3. Oraciones repetidas con otras palabras (dos artículos que dicen lo mismo): marca **ambas**.
4. Pregunta trampa: si el corpus **sí** contiene la respuesta, marca la evidencia (p. ej. T1); si no hay nada,
   deja todo vacío y marca la pregunta como anotada.
5. La columna *Puntos clave* es solo una pista automática; una oración puede ser evidencia sin ella, y tenerla
   sin serlo (p. ej. un año suelto).
6. Las oraciones están ordenadas por artículo y posición, **no** por relevancia ni por método.
7. Al terminar una pregunta marca `[x]` en **Anotada**. Las no marcadas se excluyen de las métricas (no cuentan
   como ceros).

**Alcance:** las oraciones candidatas se reunieron con varios métodos (búsqueda densa, BM25, BM25 lematizado,
puntos clave y los chunks recuperados por las seis configuraciones). Lo que no aparece aquí se asume no relevante.
Si notas una evidencia importante que falta, añádela al final de la tabla con su `Ref` o avísame.


---

## F2 (factual)

**Pregunta:** ¿Quién dio el Grito de Independencia?
**Puntos clave (guía, no juez):** Miguel Hidalgo; Dolores Hidalgo; 16 septiembre 1810
**Anotada:** [ ] sí   (marca esta casilla al terminar la pregunta)

| # | Evidencia | Artículo | Oración | Puntos clave en la oración | Ref |
|---|---|---|---|---|---|
| 1 | [ ] | Benito Juárez | Fue ahí donde Juárez dio el Grito de Independencia en 1864. | — | Benito Juárez#4727-4738 |
| 2 | [ ] | Guerra de Independencia de México | En 1810, los conspiradores de Querétaro estuvieron a punto de correr la misma suerte pero, al verse descubiertos, optaron por tomar las armas el 16 de septiembre en compañía de los habitantes indígenas y campesinos del pueblo de Dolores (Guanajuato), convocados por el cura Miguel Hidalgo y Costilla. | Miguel Hidalgo, Dolores Hidalgo, 16 septiembre 1810 | Guerra de Independencia de México#355-403 |
| 3 | [ ] | Guerra de Independencia de México | Uno fue la Revolución francesa, y el otro, la independencia de Estados Unidos. | — | Guerra de Independencia de México#2453-2466 |
| 4 | [ ] | Guerra de Independencia de México | Uno de los diputados electos para asistir a las Cortes de Cádiz, fue José Eduardo de Cárdenas, diputado por Tabasco, quien el 24 de julio de 1811 presentó ante el pleno, una memoria titulada Exposición de motivos de la guerra de independencia, en la que protestaba contra las autoridades virreinales por la situación de marginación y pobreza en que se encontraban los indígenas y mestizos novohispanos, y mostraba las … | — | Guerra de Independencia de México#5723-5794 |
| 5 | [ ] | Guerra de Independencia de México | Entre sus revolucionarias propuestas estaban: la organización de la enseñanza gratuita, sin ninguna distinción de clases sociales y sin la exclusión de los indios; crear sociedades agrícolas de producción; otorgar libertad de comercio; creación de ayuntamientos por elección popular; y división del gobierno en tres poderes: Legislativo, Ejecutivo y Judicial. | — | Guerra de Independencia de México#5794-5844 |
| 6 | [ ] | Guerra de Independencia de México | La etapa de inicio de la Guerra de Independencia de México corresponde al levantamiento popular encabezado por Miguel Hidalgo y Costilla. | Miguel Hidalgo | Guerra de Independencia de México#5849-5870 |
| 7 | [ ] | Guerra de Independencia de México | Los miembros de la conspiración se hallaban sin una base de apoyo en ese momento, por lo que Hidalgo tuvo que convocar al pueblo de Dolores a sublevarse en contra de las autoridades españolas el 16 de septiembre de 1810. | Dolores Hidalgo, 16 septiembre 1810 | Guerra de Independencia de México#5895-5935 |
| 8 | [ ] | Guerra de Independencia de México | En ese lugar, Hidalgo convocó a los asistentes a levantarse contra el mal gobierno, en un acto que es conocido como Grito de Dolores y se considera el inicio de la guerra por la independencia mexicana. | Dolores Hidalgo | Guerra de Independencia de México#6294-6330 |
| 9 | [ ] | Guerra de Independencia de México | Este documento declaraba la independencia de la nación, la soberanía popular, la religión católica como única, la supresión de obvenciones, la división de poderes, la igualdad ante la ley, la abolición de las castas, la abolición de la esclavitud, la eliminación de la tortura, e instituía la celebración del 12 de diciembre para la Virgen de Guadalupe y el 16 de septiembre para conmemorar el inicio de la guerra de … | Miguel Hidalgo | Guerra de Independencia de México#14013-14088 |
| 10 | [ ] | Guerra de Independencia de México | Este fue un punto de discordia con López Rayón quien manifestó no estar de acuerdo con el primer punto mencionado en los Sentimientos de la Nación, pues defendía que la tesis que había abrazado el movimiento autonomista de 1808, debería seguir subsistiendo, es decir, América era dependiente del rey de España, pero no de la nación española, por tanto, la independencia buscada no era con respecto a la Corona, sino del … | — | Guerra de Independencia de México#14157-14236 |
| 11 | [ ] | Guerra de Independencia de México | Durante el congreso se pronunciaron otros discursos políticos de mayor o menor importancia, pero el 6 de noviembre de 1813, día de la clausura, se leyó el Acta Solemne de la Declaración de Independencia de la América Septentrional, la cual fue redactada por Carlos María de Bustamante y Andrés Quintana Roo. | — | Guerra de Independencia de México#14242-14293 |
| 12 | [ ] | Guerra de Independencia de México | Historia de México, desde los primeros movimientos que depararon su independencia en 1808 hasta la época presente. | — | Guerra de Independencia de México#32241-32258 |
| 13 | [ ] | Guerra de Independencia de México | Cronología de la Independencia (1808-1821) (1a. edición). | — | Guerra de Independencia de México#32436-32443 |
| 14 | [ ] | Guerra de Independencia de México | «Versiones del grito de Dolores y algo más». | — | Guerra de Independencia de México#32699-32707 |
| 15 | [ ] | Guerra de Independencia de México | Memoria de las revoluciones en México. | — | Guerra de Independencia de México#32712-32718 |
| 16 | [ ] | Guerra de Independencia de México | Atlas de historia de la revolución de independencia. | — | Guerra de Independencia de México#33480-33488 |
| 17 | [ ] | Historia de México | La madrugada del 16 de septiembre de 1810, Miguel Hidalgo y Costilla, llamó a la insurgencia al pueblo de Dolores (Guanajuato). | Miguel Hidalgo, Dolores Hidalgo, 16 septiembre 1810 | Historia de México#15465-15486 |
| 18 | [ ] | Historia de México | La profundización y radicalización del movimiento insurgente llevó a la convocatoria, de parte de Morelos de una asamblea nacional para gestar la independencia absoluta. | — | Historia de México#16655-16679 |
| 19 | [ ] | Historia de México | Así, tras 10 días de intenso debate y acuerdos entre ambos, el 24 de febero de 1821 proclaman el Plan de Iguala que proclamaba la Independencia de la América Septentrional bajo tres garantías: independencia, unión y religión. | — | Historia de México#17714-17751 |
| 20 | [ ] | Historia de México | Esa noche, los amotinados destruyeron el mercado de El Parián, el más grande del país, al grito de Viva Guerrero. | — | Historia de México#21917-21937 |
| 21 | [ ] | Historia de México | El anuncio de una constitución con derechos sociales, nacida de una revolución con el fin de derrocar gobernantes y dictaduras, avivió más la llama de las revueltas sociales. | — | Historia de México#48503-48531 |
| 22 | [ ] | Historia de México | 130.º. Cerraron su sesión al grito de Viva Cristo Rey. | — | Historia de México#51986-51996 |
| 23 | [ ] | Historia de México | Con tanto apoyo y fiel a sus ideales socialistas, el 15 de septiembre de 1936 al dar el grito de independencia también gritó Viva la República Española. | — | Historia de México#57383-57410 |
| 24 | [ ] | Miguel Hidalgo y Costilla | Destacó iniciando la primera etapa de la Guerra de Independencia de México con un acto conocido en la historiografía mexicana como Grito de Dolores. | — | Miguel Hidalgo y Costilla#65-89 |
| 25 | [ ] | Miguel Hidalgo y Costilla | Dirigió militar y políticamente la primera parte del movimiento independentista pero, tras una serie de derrotas, fue capturado el 21 de marzo de 1811, después de casi seis meses de iniciada la revuelta, y llevado prisionero a la ciudad de Chihuahua, fue juzgado y fusilado el 30 de julio del mismo año en Chihuahua. | — | Miguel Hidalgo y Costilla#89-143 |
| 26 | [ ] | Miguel Hidalgo y Costilla | Reunida buena parte de la población en el atrio de la iglesia, Hidalgo lanzó el ya famoso Grito de Dolores, comenzando formalmente la guerra de Independencia. | Dolores Hidalgo | Miguel Hidalgo y Costilla#2202-2228 |
| 27 | [ ] | Miguel Hidalgo y Costilla | Ante ello, los caudillos se vieron obligados a escapar con rumbo a Aguascalientes, perdiendo en la derrota gran cantidad de dinero, armas y tropas, y quedando herida de muerte la primera etapa de la guerra de Independencia. | — | Miguel Hidalgo y Costilla#6008-6045 |
| 28 | [ ] | Miguel Hidalgo y Costilla | El 16 de septiembre de 1810, llevando como estandarte a la virgen de Guadalupe, lanzó el llamado grito de Dolores que inició la gesta independentista. | 16 septiembre 1810 | Miguel Hidalgo y Costilla#8873-8898 |
| 29 | [ ] | Miguel Hidalgo y Costilla | Historia de Méjico: desde los primeros movimientos que prepararon su independencia en el año de 1808 hasta la época presente.. | — | Miguel Hidalgo y Costilla#9095-9115 |
| 30 | [ ] | Miguel Hidalgo y Costilla | Historia de Méjico: desde los primeros movimientos que prepararon su independencia en el año de 1808 hasta la época presente (Edición Facsimilar). | — | Miguel Hidalgo y Costilla#9124-9146 |
| 31 | [ ] | Miguel Hidalgo y Costilla | Cronología de la Independencia (1808-1821) (Primera edición). | — | Miguel Hidalgo y Costilla#9173-9180 |
| 32 | [ ] | Miguel Hidalgo y Costilla | De la insurrección a la independencia. | — | Miguel Hidalgo y Costilla#9313-9319 |
| 33 | [ ] | Virreinato de Nueva España | Esta última fue el antecedente directo de la independencia de México, la que, al consumarse en 1821, desintegró el virreinato y dio paso al Primer Imperio mexicano, en el que finalmente se coronaría Agustín de Iturbide. | — | Virreinato de Nueva España#624-660 |
| 34 | [ ] | Virreinato de Nueva España | La conspiración fue descubierta e Hidalgo adelantó la insurrección para el 16 de septiembre, en la madrugada, cuando inició la guerra de la Independencia de México, con el hecho conocido como Grito de Dolores. | Dolores Hidalgo | Virreinato de Nueva España#5261-5295 |
| 35 | [ ] | Virreinato de Nueva España | Fue de esta planta que Miguel Hidalgo obtendría recursos en su época de párroco de Dolores. | Miguel Hidalgo, Dolores Hidalgo | Virreinato de Nueva España#14030-14046 |

---

## C2 (causalidad)

**Pregunta:** ¿Por qué cayó el Imperio Azteca?
**Puntos clave (guía, no juez):** Alianzas con tlaxcaltecas; enfermedades; superioridad militar española; muerte de Moctezuma
**Anotada:** [ ] sí   (marca esta casilla al terminar la pregunta)

| # | Evidencia | Artículo | Oración | Puntos clave en la oración | Ref |
|---|---|---|---|---|---|
| 1 | [ ] | Civilización maya | En el siglo xvi el Imperio español conquistó la región mesoamericana, y tras una larga serie de campañas militares la última ciudad maya cayó en 1697. | — | Civilización maya#429-455 |
| 2 | [ ] | Civilización maya | El florecimiento cultural del Preclásico Tardío experimentó un colapso en el siglo i d. C., y muchas de las grandes ciudades mayas de esta época fueron abandonados; se desconoce la causa de este colapso. | — | Civilización maya#1948-1982 |
| 3 | [ ] | Civilización maya | Después de la caída de Chichén Itzá, la región maya carecía de un poder dominante hasta el surgimiento de la ciudad de Mayapán en el siglo xii. | — | Civilización maya#3409-3436 |
| 4 | [ ] | Conquista de México | Los españoles basaban su riqueza en las encomiendas, pero debido a que la población nativa había sido diezmada por las campañas de conquista y las enfermedades, los colonos estaban ansiosos de conseguir nuevas oportunidades de medro. | enfermedades | Conquista de México#689-725 |
| 5 | [ ] | Conquista de México | A pesar del anuncio de exterminio los caballos, las armas y las tácticas militares españolas se impusieron a los tlaxcaltecas, quienes atacaban de forma inarticulada, sin cooperar entre sí, tratando siempre de capturar enemigos en lugar de liquidarlos. | superioridad militar española | Conquista de México#7332-7370 |
| 6 | [ ] | Cultura teotihuacana | De Teotihuacán a los aztecas: antología de fuentes e interpretaciones históricas, 123-129. | — | Cultura teotihuacana#13172-13184 |
| 7 | [ ] | Hernán Cortés | Los aztecas creían en un mito de origen tolteca, según el cual el mundo en que vivían debía desaparecer. | — | Hernán Cortés#4517-4536 |
| 8 | [ ] | Hernán Cortés | Por esto, los aztecas consideraban que los españoles eran teules (de teolt, dios) que marcharían sobre ellos inexorablemente. | — | Hernán Cortés#4642-4660 |
| 9 | [ ] | Hernán Cortés | Cortés, al informarse de qué se trataba, animó a líder totonaca Quauhtlaebana a liberarse del yugo azteca. | — | Hernán Cortés#5433-5450 |
| 10 | [ ] | Historia de México | Su muerte significó el fin de la Unidad Mixteca de Oaxaca. | — | Historia de México#5284-5295 |
| 11 | [ ] | Historia de México | Así estaba por iniciar el Imperio Azteca. | — | Historia de México#6060-6067 |
| 12 | [ ] | Historia de México | A su muerte, Nezahualpilli recibió el trono de Texcoco y el Imperio Azteca le envió a Chalchiunenetzin como concubina para casarse. | — | Historia de México#6282-6303 |
| 13 | [ ] | Historia de México | Esto supuso el comienzo del expansionismo azteca pues ordenó ataques contra tarascos, matlatzincas, chontales y cuitlatecos. | — | Historia de México#6528-6544 |
| 14 | [ ] | Historia de México | Su avance destruyó por completo a la Gran Tenochtitlán, se sabe que mientras los españoles saqueaban los templos, los tlaxcaltecas aliados capturaban niños y mujeres para comer sus carnes en sacrificio ritual. | — | Historia de México#8706-8738 |
| 15 | [ ] | Historia de México | Esa opulencia que crecía en la Nueva España fue pronto codiciada por los países europeos enemigos de España, así que aprovechando los rumores de las muchas enfermedades del rey y la desatención que ponía sobre los reinos, iniciaron ataques piratas en las costas del Golfo de México. | enfermedades | Historia de México#12105-12152 |
| 16 | [ ] | Imperio azteca | El Imperio mexica o Triple Alianza (del náhuatl: Exkan Tlahtoloyan o Ēxcān Tlahtōlōyān ‘Los tres lugares donde se dan órdenes’), llamado también Imperio azteca y —con más precisión— Imperio tenochca, fue un imperio organizado en una confederación compleja, multiétnica y flexible de ciudades estado con situaciones políticas diversas, que existió en el área central de Mesoamérica durante el Posclásico Tardío hasta la … | — | Imperio azteca#3-67 |
| 17 | [ ] | Imperio azteca | A partir de entonces, los territorios del Imperio azteca se fueron ampliando hasta llegar a ocupar el centro de México, la zona central de Oaxaca, la costa del golfo de México, Guerrero y el Soconusco. | — | Imperio azteca#219-254 |
| 18 | [ ] | Imperio azteca | El fin del Imperio azteca ocurrió el 13 de agosto de 1521, cuando los españoles —en alianza con los tlaxcaltecas y totonacas, entre otros pueblos indígenas— derrotaron la resistencia mexica en Tenochtitlan y Tlatelolco. | — | Imperio azteca#254-288 |
| 19 | [ ] | Imperio azteca | Fue encabezado por los mexicas —mal conocidos como aztecas—, un pueblo que, de acuerdo con algunos documentos históricos como la Tira de la Peregrinación, era originario de un sitio —tal vez mítico— conocido como Aztlán, al que se suele ubicar fuera de los confines de Mesoamérica. | — | Imperio azteca#1244-1290 |
| 20 | [ ] | Imperio azteca | Originalmente, el imperio azteca era una alianza suelta entre tres ciudades: Tenochtitlan, Texcoco y el socio menor, Tlacopan. | — | Imperio azteca#2235-2253 |
| 21 | [ ] | Imperio azteca | Aquí los mexicas se limitaron a construir un campamento comercial, el cual era el medio de contacto entre el Imperio azteca y los reinos fragmentados de los mayas. | — | Imperio azteca#9978-10006 |
| 22 | [ ] | Imperio azteca | El actual territorio del estado México fue el principal y mayor tributario de maderas, carnes y vegetales del Imperio azteca. | — | Imperio azteca#10197-10217 |
| 23 | [ ] | Imperio azteca | Y de donde se obtuvo parte de lo que fue la cultura azteca. | — | Imperio azteca#10217-10230 |
| 24 | [ ] | Imperio azteca | Aztec Warfare: Imperial Expansion and Political Control (en inglés). | — | Imperio azteca#10716-10725 |
| 25 | [ ] | Imperio azteca | Santamarina Novillo, Carlos, El sistema de dominación azteca: el Imperio Tepaneca. | — | Imperio azteca#10875-10886 |
| 26 | [ ] | Imperio azteca | Wikimedia Commons alberga una categoría multimedia sobre Imperio azteca. | — | Imperio azteca#10948-10957 |
| 27 | [ ] | Moctezuma II | Sin embargo, sus gobiernos no duraron mucho tiempo, pues el imperio caería bajo control español en agosto de 1521, un año después de su muerte. | — | Moctezuma II#692-717 |
| 28 | [ ] | Moctezuma II | La mayoría de las reformas y políticas de Moctezuma no durarían mucho después de su muerte, pues tras pasar un año de su muerte, las fuerzas castellanas y tlaxcaltecas lograron derrotar a las fuerzas del Imperio mexica durante la conquista de México, cayendo bajo control europeo el 13 de agosto de 1521. | muerte de Moctezuma | Moctezuma II#2633-2685 |
| 29 | [ ] | Moctezuma II | Este acueducto fue destruido a menos de un año de la muerte de Moctezuma, durante el sitio de Tenochtitlan en las etapas tardías de la conquista de México en mayo de 1521, cuando las fuerzas castellanas decidieron destruirlo para cortar el suministro de agua de la ciudad. | muerte de Moctezuma | Moctezuma II#4036-4083 |
| 30 | [ ] | Moctezuma II | Parte de Tenochtitlán se inundó. | — | Moctezuma II#12428-12433 |
| 31 | [ ] | Moctezuma II | A pesar de que soldados como Díaz del Castillo dicen que este fue el motivo principal del arresto, algunos historiadores contemporáneos a la Conquista de México, como Francisco López de Gómara, sospecharon que Cortés ya planeaba arrestar a Moctezuma para usurpar el dominio de México antes de conocerlo, y la historia de la muerte de Escalante fue simplemente una excusa para ejecutar este plan. | muerte de Moctezuma | Moctezuma II#14852-14916 |
| 32 | [ ] | Virreinato de Nueva España | La conquista de Yucatán fue la más tardía de las que finalmente integraron el virreinato de la Nueva España, ya que los últimos reductos mayas no fueron dominados íntegramente hasta el año de 1697 —es decir, más de siglo y medio después de la conquista de México—, con la conquista de Tayasal. | — | Virreinato de Nueva España#1074-1126 |
| 33 | [ ] | Virreinato de Nueva España | Varias premoniciones en años anteriores hicieron creer a Moctezuma Xocoyotzin, soberano azteca o tlatoani, que el fin de su imperio estaba cerca. | — | Virreinato de Nueva España#1396-1418 |
| 34 | [ ] | Virreinato de Nueva España | Los españoles decidieron aprovechar la situación para obtener riquezas e influencia dentro de la corte azteca. | — | Virreinato de Nueva España#1460-1476 |
| 35 | [ ] | Virreinato de Nueva España | Las estrategias indígenas con la ayuda de los tlatelolcas lograron echar de la ciudad a los conquistadores, que en el acto perdieron cerca de mil soldados y varios caudales de dinero y oro. | — | Virreinato de Nueva España#1550-1583 |
| 36 | [ ] | Virreinato de Nueva España | Sin embargo, desde el transcurso mismo de la conquista ocurrió un brusco descenso en la población indígena de Nueva España, causado por el contacto con el mundo español, debido a las enfermedades traídas por los conquistadores, como viruela y tuberculosis, a las cuales los lugareños no podían resistir por su falta de defensas. | enfermedades | Virreinato de Nueva España#9016-9069 |
| 37 | [ ] | Virreinato de Nueva España | Los indígenas causaban muchos problemas a sus amos españoles, como rebeldía y poca resistencia a las enfermedades. | enfermedades | Virreinato de Nueva España#10169-10186 |

---

## R1 (relacional)

**Pregunta:** ¿Qué relación tuvo Juárez con la Guerra de Reforma?
**Puntos clave (guía, no juez):** Juárez lideró el bando liberal; promulgó las Leyes de Reforma; fue presidente durante el conflicto
**Anotada:** [ ] sí   (marca esta casilla al terminar la pregunta)

| # | Evidencia | Artículo | Oración | Puntos clave en la oración | Ref |
|---|---|---|---|---|---|
| 1 | [ ] | Benito Juárez | Juárez es considerado un símbolo de soberanía nacional, resistencia, libertad y legalidad al liderar a su país durante la Guerra de Reforma y la Segunda Intervención Francesa. | — | Benito Juárez#71-98 |
| 2 | [ ] | Benito Juárez | Juárez marcó un parteaguas en la historia nacional y fue protagonista de primer nivel de esta época. | — | Benito Juárez#163-180 |
| 3 | [ ] | Benito Juárez | La razón fue la duda de los golpistas ante su posición, ya que Juárez nunca se declaró abiertamente en contra ni a favor del conflicto, irónicamente causado por la ley cuyas bases él mismo había ayudado a sentar. | — | Benito Juárez#2757-2795 |
| 4 | [ ] | Benito Juárez | Ante esto, Juárez solicitó al congreso facultades extraordinarias. | — | Benito Juárez#3585-3593 |
| 5 | [ ] | Benito Juárez | La encomienda de Juárez era asegurarse que los Estados Unidos estuvieran del lado de la República y en contra del imperialismo francés. | — | Benito Juárez#4486-4508 |
| 6 | [ ] | Benito Juárez | De esto había tenido noticia Juárez. | — | Benito Juárez#5129-5135 |
| 7 | [ ] | Benito Juárez | Juárez dijo: "No puedo creer que los hacendados de la región piensen más en su beneficio personal que en los inmensos sacrificios que la patria hace por darles orden y paz; mándame una lista de todos los | — | Benito Juárez#9654-9691 |
| 8 | [ ] | Benito Juárez | Juárez sale rumbo a Palacio Nacional por "El paseo de la Emperatriz", que desde ese momento cambia de nombre a paseo de la Reforma. | — | Benito Juárez#11185-11209 |
| 9 | [ ] | Benito Juárez | Luego de pasar por el paseo de la Reforma, Juárez y su comitiva se dirigen hacia el Palacio de Minería por la que hoy es la avenida Juárez. | — | Benito Juárez#11221-11249 |
| 10 | [ ] | Benito Juárez | Juárez decía a menudo que eran los tiempos de la paz y la concordia. | — | Benito Juárez#12074-12088 |
| 11 | [ ] | Benito Juárez | Existieron otros altercados militares durante 1871 que fueron controlados pero que reflejaban la inestabilidad política de Juárez y el apoyo armado a Porfirio Díaz. | — | Benito Juárez#13756-13780 |
| 12 | [ ] | Benito Juárez | Juárez tuvo la insistencia de los ministros de relaciones exteriores José María Lafragua y el ministro de la Guerra el general Alatorre, en esa tarde ambos pidieron ver al presidente para recibir instrucciones. | — | Benito Juárez#14240-14273 |
| 13 | [ ] | Benito Juárez | La historia de Juárez también llegó al Cine estadounidense. | — | Benito Juárez#14905-14914 |
| 14 | [ ] | Benito Juárez | Juárez fue ferviente en la práctica masónica. | — | Benito Juárez#15476-15483 |
| 15 | [ ] | Benito Juárez | Juárez y sus contemporáneos (1.ª edición). | — | Benito Juárez#15833-15839 |
| 16 | [ ] | Benito Juárez | Bibliografía sobre Benito Juárez. | — | Benito Juárez#16119-16123 |
| 17 | [ ] | Guerra de Reforma | La Guerra de Reforma, también conocida como la guerra de los tres años, fue una guerra civil que aconteció en México desde el 17 de diciembre de 1857 al 11 de enero de 1861, como consecuencia de la promulgación de la Constitución de 1857 y en especial de las llamadas Leyes de Reforma. | promulgó las Leyes de Reforma | Guerra de Reforma#4-57 |
| 18 | [ ] | Guerra de Reforma | Comonfort trató de buscar una reconciliación con el partido liberal; encarceló a Juárez y llevó a cabo enfrentamientos armados contra los conservadores, en los cuales saldría mal librado. | — | Guerra de Reforma#644-672 |
| 19 | [ ] | Guerra de Reforma | Juárez estableció su gobierno, en un primer momento, en Guanajuato, mientras Zuloaga gobernaba en la capital con las llamadas Cinco Leyes, que de hecho derogaban algunas de las reformas liberales como la Ley Lerdo, la Ley Iglesias y la Ley Juárez, entre otras. | promulgó las Leyes de Reforma | Guerra de Reforma#768-811 |
| 20 | [ ] | Guerra de Reforma | Las leyes decretadas por Juárez en México en 1859 y 1860, mientras se encontraba situado en el puerto de Veracruz, conocidas como Leyes de Reforma, son consideradas por algunos autores como el punto de quiebre de esta guerra. | promulgó las Leyes de Reforma | Guerra de Reforma#935-973 |
| 21 | [ ] | Guerra de Reforma | Leyes de Reforma y Etapas de la Reforma en México. | promulgó las Leyes de Reforma | Guerra de Reforma#1857-1867 |
| 22 | [ ] | Hernán Cortés | Fue de inestimable ayuda su relación con una mujer nativa, doña Marina (la Malinche), que le sirvió de intérprete y con quien tuvo un hijo llamado Martín. | — | Hernán Cortés#216-243 |
| 23 | [ ] | Historia de México | Así mientras Zuloaga derogaba las leyes de reforma, Juárez intentaría hacerlas cumplir en la capital de Guanajuato. | promulgó las Leyes de Reforma | Historia de México#29716-29733 |
| 24 | [ ] | Historia de México | Rompiendo las líneas defensivas en Veracruz y luego Córdoba, Zaragoza se apresuba a preparar un ejército en Puebla. | — | Historia de México#31368-31386 |
| 25 | [ ] | Historia de México | La caída era inevitable, Juárez ordenó llevarse todos los archivos del gobierno para establecerse, como ya había pasado en la guerra de Reforma, en otro lugar provisional. | — | Historia de México#32081-32108 |
| 26 | [ ] | Historia de México | Si bien la idea era introducir gobernantes de pensamiento liberal en estas ciudades, los verdaderos liberales le eran fiel a Juárez. | — | Historia de México#33243-33264 |
| 27 | [ ] | Historia de México | Sin quererlo, Maximiliano estaba dándole recursos a Juárez para lograr con apoyo de los nuevos estados liberales, una guerra de guerrillas. | — | Historia de México#33293-33314 |
| 28 | [ ] | Historia de México | Fue el círculo cercano a Juárez quien le hizo ver la guerra ya no era por defensa de las leyes liberales o la reforma, sino por soberanía nacional. | promulgó las Leyes de Reforma | Historia de México#33428-33456 |
| 29 | [ ] | Historia de México | Por eso cuando Juárez retornó triunfal como presidente a la Ciudad de México en julio de 1867, la mejor forma en que pudo legitimar el poder republicano fue restablecer la Constitución de 1857, ejecutar de nuevo las Leyes de Reforma y llamar a elecciones el 22 de septiembre. | promulgó las Leyes de Reforma | Historia de México#34498-34546 |
| 30 | [ ] | Historia de México | Desde el 31 de diciembre de 1867, Julio Chávez López había proclamado en Chalco (Estado de México) el Manifiesto a todos los oprimidos y los pobres de México y del universo, que por primera vez intruduce en la lucha las ideas socialistas para reformar la propiedad agraria y devolverla a los pueblos a quienes Juárez se las había arrebatado en su plan de desamortización. | — | Historia de México#34971-35035 |
| 31 | [ ] | Historia de México | El movimiento armado inició en Texcoco con el apoyo del general Miguel Negrete, que tomó los fuertes de Loreto y Guadalupe; pero fue vencido, aprehendido, procesado y sentenciado a muerte; sin embargo, el general Porfirio Díaz le concedió su indulto por su pasado en la participación en el sitio de Puebla. | — | Historia de México#35035-35086 |
| 32 | [ ] | Historia de México | Tras la muerte de Juárez, los adheridos al Plan de la Noria sin motivo para combatir, acordaron el cese al fuego tras la amnistía emitida por el interino Sebastián Lerdo de Tejada había expedido una amnistía. | — | Historia de México#35782-35818 |
| 33 | [ ] | Historia de México | Nadie esperaba que Lerdo fuese más radical que Juárez pues elevó las Leyes de Reforma a nivel constitucional, así los estados que habían intentado sortearlas ya no tenían pretexto de no cumplirlas y eso abarcó también a los funcionarios de gobierno. | promulgó las Leyes de Reforma | Historia de México#36043-36084 |
| 34 | [ ] | Miguel Hidalgo y Costilla | La guerra en la región de Guadalajara. | — | Miguel Hidalgo y Costilla#9319-9326 |
| 35 | [ ] | Porfiriato | El clero recobró gran parte del poder perdido con las Leyes de Reforma y la guerra de los Tres Años. | promulgó las Leyes de Reforma | Porfiriato#4819-4839 |
| 36 | [ ] | Virreinato de Nueva España | La importancia de la imagen radica en que durante siglos ha tenido un papel preponderante en la historia de México, como símbolo patrio no oficial, ya que su fiesta (12 de diciembre) no fue abolida del calendario con las Leyes de Reforma, inspiró a grupos insurgentes como estandarte de su lucha y es considerada por la mayor parte del pueblo mexicano y la Iglesia católica como la patrona de México y de toda América. | promulgó las Leyes de Reforma | Virreinato de Nueva España#16726-16800 |

---

