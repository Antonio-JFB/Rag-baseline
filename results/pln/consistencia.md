# Consistencia intra-anotador

Re-anotación a ciegas de 3 preguntas (F2, C2, R1), una por tipo de dificultad (factual, causal, relacional), con las mismas reglas y sin consultar la hoja original. La comparación la genera `python evaluation/pln_consistencia.py`.

## Acuerdo

| Pregunta | Tipo | Candidatas | Original | Re-anotación | En ambas | Jaccard | Kappa |
|---|---|---|---|---|---|---|---|
| F2 | factual | 35 | 9 | 9 | 9 | 1.00 | 1.00 |
| C2 | causal | 37 | 7 | 9 | 4 | 0.33 | 0.36 |
| R1 | relacional | 36 | 10 | 8 | 4 | 0.29 | 0.26 |
| **Total** | | 108 | 26 | 26 | 17 | 0.49 | **0.54** |

Kappa global de 0.54: acuerdo **moderado** en la escala de Landis y Koch. Es perfecto en la factual y bajo en las dos abiertas.

## Dónde está el desacuerdo

No está en oraciones que respondan claramente la pregunta: esas coinciden en ambas anotaciones. Está en la **frontera de lo que cuenta como evidencia** en preguntas abiertas:

- **C2 (¿Por qué cayó el Imperio Azteca?)**
  - Ambas anotaciones coinciden en la derrota de 1521 con los aliados indígenas y en la caída de la población por las epidemias.
  - El original incluía causas de contexto: la encomienda, la "poca resistencia a las enfermedades".
  - La re-anotación incluye causas militares y políticas: tácticas y armas, alianza con los totonacas, las premoniciones de Moctezuma.
  - Son causas distintas e igual de defendibles. La pregunta admite varias respuestas válidas.
- **R1 (¿Qué relación tuvo Juárez con la Guerra de Reforma?)**
  - El original marcaba oraciones sobre las **Leyes de Reforma** aunque no mencionaran a Juárez en la guerra: su restablecimiento en 1867, Lerdo, el clero en el Porfiriato.
  - La re-anotación marca oraciones sobre **el papel de Juárez** en el conflicto: su encarcelamiento, su postura ante el golpe, su gobierno itinerante.
  - La diferencia es cuánto se acepta la relación indirecta Juárez → Leyes → guerra.

**Lectura:** la regla 1 de la hoja ("una oración que solo menciona el tema no es evidencia") funciona en preguntas con un dato puntual. No basta para delimitar preguntas causales y relacionales, donde el conjunto de respuestas válidas es abierto. Es una limitación del gold, no solo del anotador.

## ¿Cambian las conclusiones?

Se recalcularon todas las métricas sustituyendo la anotación original de F2, C2 y R1 por la re-anotación (resto igual; mismo bootstrap y semilla).

**Recall de evidencia, contrastes planeados (diferencia, p Holm)**

| Contraste | Vista A original | Vista A re-anotada | Vista B original | Vista B re-anotada |
|---|---|---|---|---|
| H1 lemas − BM25 simple | +0.063, 0.66 | +0.082, 0.61 | +0.063, 0.55 | +0.082, 0.51 |
| H2a párrafos − baseline | −0.052, 0.44 | −0.059, 0.22 | **+0.132, 0.047** | **+0.129, 0.047** |
| H2b ventana 64 − baseline | −0.032, 1.00 | −0.031, 1.00 | **+0.107, 0.041** | **+0.110, 0.041** |
| H2c párrafos − ventana 64 | −0.020, 1.00 | −0.028, 1.00 | +0.025, 1.00 | +0.020, 1.00 |
| H3 BM25 simple − densa | −0.009, 1.00 | −0.002, 1.00 | −0.009, 1.00 | −0.002, 1.00 |
| Hy1 híbrida − densa | +0.032, 1.00 | +0.047, 0.66 | +0.032, 1.00 | +0.047, 0.53 |
| Hy2 híbrida − BM25 simple | +0.041, 1.00 | +0.049, 0.98 | +0.041, 1.00 | +0.049, 0.74 |

Ningún contraste cambia de signo ni de decisión:
- H2a y H2b siguen siendo los únicos significativos, en la Vista B.
- H1 sigue como tendencia no confirmada.
- H3 y la híbrida siguen sin diferencia.

Las medias por configuración cambian a lo más 0.02 en Recall.

Las conclusiones son **robustas a la inconsistencia observada**. Esto se explica por dos razones:
1. Las oraciones en disputa son casi siempre las mismas que las configuraciones recuperan o pierden juntas.
2. Solo 2 de 17 preguntas cambian.

## Limitaciones de esta medición

- Son 3 preguntas y la misma persona. Mide la estabilidad del criterio en el tiempo, no el acuerdo entre personas.
- No se re-anotó ninguna comparativa ni multi-hop. Por lo observado en C2 y R1, es probable que también tengan acuerdo bajo.
- **Para el reporte:** presentar el kappa por tipo y declarar que la evidencia de preguntas abiertas tiene una frontera difusa. **Para la tesis:** usar esto como referencia del criterio relativo del juez LLM, que debe coincidir con mi anotación al menos tanto como mis dos anotaciones coinciden entre sí.

_Los análisis completos de la comparación quedan fuera del repositorio. Se regeneran sustituyendo los bloques de F2, C2 y R1 de `anotacion_evidencia.md` por los de `reanotacion.md` y corriendo `pln_metrics.py --annotation <archivo>`._
