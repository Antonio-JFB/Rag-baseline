# Comparación: cosine (A, referencia) vs cosine_paragraph (B)

Anotadas: A = 20/20, B = 20/20. **Preguntas comparables (anotadas en ambas): 20.**

Δ = B − A. En **negritas**, diferencias de 0.20 o más. Mismas reglas de cálculo que `metrics.py` (la fila «Fuentes:» no cuenta; las copias exactas cuentan una vez). Con pocas preguntas, una diferencia puede ser ruido de una sola pregunta.

## Agregados (sobre las preguntas comparables)

| Métrica | A | B | Δ | n con dato (A/B) |
|---|---|---|---|---|
| Precision@5 | 0.55 | 0.41 | -0.13 | 20/20 |
| MRR | 0.80 | 0.72 | -0.08 | 20/20 |
| Recall@5 | 0.73 | - | - | 18/0 |
| Faithfulness | 0.93 | 0.97 | +0.05 | 20/20 |

## Por tipo de pregunta

| Tipo | n | P@5 A→B | MRR A→B | Faithfulness A→B |
|---|---|---|---|---|
| factual | 5 | 0.51 → 0.52 (+0.01) | 1.00 → 0.80 (-0.20) | 0.70 → 1.00 (**+0.30**) |
| causalidad | 4 | 0.46 → 0.38 (-0.09) | 1.00 → 0.88 (-0.12) | 1.00 → 1.00 (+0.00) |
| comparativa | 3 | 0.93 → 0.73 (-0.20) | 0.83 → 1.00 (+0.17) | 1.00 → 1.00 (+0.00) |
| relacional | 3 | 0.67 → 0.40 (**-0.27**) | 0.75 → 0.67 (-0.08) | 1.00 → 0.83 (-0.17) |
| multihop | 2 | 0.80 → 0.30 (**-0.50**) | 1.00 → 0.75 (**-0.25**) | 1.00 → 1.00 (+0.00) |
| trampa | 3 | 0.07 → 0.07 (+0.00) | 0.11 → 0.17 (+0.06) | 1.00 → 1.00 (+0.00) |

## Por pregunta

| Pregunta | Tipo | P@5 A | P@5 B | Δ | MRR A | MRR B | Δ | Faith A | Faith B | Δ |
|---|---|---|---|---|---|---|---|---|---|---|
| F1 | factual | 0.40 | 0.20 | **-0.20** | 1.00 | 1.00 | +0.00 | 0.50 | 1.00 | **+0.50** |
| F2 | factual | 0.33 | 0.00 | **-0.33** | 1.00 | 0.00 | **-1.00** | 1.00 | 1.00 | +0.00 |
| F3 | factual | 0.40 | 0.60 | +0.20 | 1.00 | 1.00 | +0.00 | 1.00 | 1.00 | +0.00 |
| F4 | factual | 0.80 | 1.00 | +0.20 | 1.00 | 1.00 | +0.00 | 1.00 | 1.00 | +0.00 |
| F5 | factual | 0.60 | 0.80 | **+0.20** | 1.00 | 1.00 | +0.00 | 0.00 | 1.00 | **+1.00** |
| C1 | causalidad | 0.60 | 0.50 | -0.10 | 1.00 | 1.00 | +0.00 | 1.00 | 1.00 | +0.00 |
| C2 | causalidad | 0.60 | 0.20 | **-0.40** | 1.00 | 1.00 | +0.00 | 1.00 | 1.00 | +0.00 |
| C3 | causalidad | 0.25 | 0.20 | -0.05 | 1.00 | 1.00 | +0.00 | 1.00 | 1.00 | +0.00 |
| C4 | causalidad | 0.40 | 0.60 | +0.20 | 1.00 | 0.50 | **-0.50** | 1.00 | 1.00 | +0.00 |
| V1 | comparativa | 0.80 | 0.80 | +0.00 | 0.50 | 1.00 | **+0.50** | 1.00 | 1.00 | +0.00 |
| V2 | comparativa | 1.00 | 0.60 | **-0.40** | 1.00 | 1.00 | +0.00 | 1.00 | 1.00 | +0.00 |
| V3 | comparativa | 1.00 | 0.80 | -0.20 | 1.00 | 1.00 | +0.00 | 1.00 | 1.00 | +0.00 |
| R1 | relacional | 0.20 | 0.60 | **+0.40** | 0.25 | 1.00 | **+0.75** | 1.00 | 0.50 | **-0.50** |
| R2 | relacional | 0.80 | 0.60 | **-0.20** | 1.00 | 1.00 | +0.00 | 1.00 | 1.00 | +0.00 |
| R3 | relacional | 1.00 | 0.00 | **-1.00** | 1.00 | 0.00 | **-1.00** | 1.00 | 1.00 | +0.00 |
| M1 | multihop | 0.60 | 0.20 | **-0.40** | 1.00 | 0.50 | **-0.50** | 1.00 | 1.00 | +0.00 |
| M2 | multihop | 1.00 | 0.40 | **-0.60** | 1.00 | 1.00 | +0.00 | 1.00 | 1.00 | +0.00 |
| T1 | trampa | 0.20 | 0.20 | +0.00 | 0.33 | 0.50 | +0.17 | 1.00 | 1.00 | +0.00 |
| T2 | trampa | 0.00 | 0.00 | +0.00 | 0.00 | 0.00 | +0.00 | 1.00 | 1.00 | +0.00 |
| T3 | trampa | 0.00 | 0.00 | +0.00 | 0.00 | 0.00 | +0.00 | 1.00 | 1.00 | +0.00 |

## Dónde cambia el retrieval (Precision@5, |Δ| ≥ 0.20)

- B mejora a A en: F5, R1
- B empeora a A en: F1, F2, C2, V2, R2, R3, M1, M2

## Latencia total (todas las preguntas, no requiere anotación)

| | Mediana | Máximo | Primera pregunta (arranque en frío) |
|---|---|---|---|
| cosine | 5.1 s | 62.9 s | 62.9 s |
| cosine_paragraph | 4.8 s | 212.9 s | 212.9 s |

La media se distorsiona por el arranque en frío de Ollama; usa la mediana.
