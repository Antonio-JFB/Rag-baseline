# Sensibilidad al umbral de cobertura

_Generado por `evaluation/pln_sensibilidad.py`. n = 17 preguntas; presupuesto de la Vista B = 1450 palabras. Umbral = fracción mínima de las palabras de una oración que **un mismo chunk** debe contener para cubrirla. Solo el 50 % es el análisis planeado; los demás son exploratorios._

## Vista A (k = 5)

### Recall de evidencia (media)

| Configuración | 30% | 50% (principal) | 100% |
|---|---|---|---|
| Densa (baseline 300/50) | 0.19 | 0.19 | 0.16 |
| Densa + párrafos (≤85 pal.) | 0.14 | 0.14 | 0.14 |
| Densa + ventana 64 (control) | 0.16 | 0.16 | 0.12 |
| BM25 simple | 0.18 | 0.18 | 0.15 |
| BM25 + lemas + stopwords | 0.25 | 0.25 | 0.25 |
| Híbrida RRF (denso + BM25 simple) | 0.22 | 0.22 | 0.18 |

### Contrastes: diferencia [IC 95 %], p Holm

| Contraste | 30% | 50% (principal) | 100% |
|---|---|---|---|
| **H1** BM25 + lemas + stopwords − BM25 simple | +0.063 [-0.006, +0.133], p = 0.656 | +0.063 [-0.006, +0.133], p = 0.656 | +0.096 [+0.038, +0.158], p = 0.055 |
| **H2a** Densa + párrafos (≤85 pal.) − Densa (baseline 300/50) | -0.052 [-0.104, -0.010], p = 0.438 | -0.052 [-0.104, -0.010], p = 0.438 | -0.023 [-0.087, +0.039], p = 1.000 |
| **H2b** Densa + ventana 64 (control) − Densa (baseline 300/50) | -0.028 [-0.102, +0.050], p = 1.000 | -0.032 [-0.106, +0.047], p = 1.000 | -0.043 [-0.101, +0.017], p = 1.000 |
| **H2c** Densa + párrafos (≤85 pal.) − Densa + ventana 64 (control) | -0.024 [-0.127, +0.061], p = 1.000 | -0.020 [-0.125, +0.063], p = 1.000 | +0.021 [-0.049, +0.083], p = 1.000 |
| **H3** BM25 simple − Densa (baseline 300/50) | -0.009 [-0.088, +0.069], p = 1.000 | -0.009 [-0.088, +0.069], p = 1.000 | -0.012 [-0.090, +0.065], p = 1.000 |
| **Hy1** Híbrida RRF (denso + BM25 simple) − Densa (baseline 300/50) | +0.032 [-0.021, +0.084], p = 1.000 | +0.032 [-0.021, +0.084], p = 1.000 | +0.015 [-0.030, +0.058], p = 1.000 |
| **Hy2** Híbrida RRF (denso + BM25 simple) − BM25 simple | +0.041 [-0.036, +0.117], p = 1.000 | +0.041 [-0.036, +0.117], p = 1.000 | +0.028 [-0.048, +0.100], p = 1.000 |

## Vista B (mismo contexto)

### Recall de evidencia (media)

| Configuración | 30% | 50% (principal) | 100% |
|---|---|---|---|
| Densa (baseline 300/50) | 0.19 | 0.19 | 0.16 |
| Densa + párrafos (≤85 pal.) | 0.32 | 0.32 | 0.32 |
| Densa + ventana 64 (control) | 0.33 | 0.30 | 0.19 |
| BM25 simple | 0.18 | 0.18 | 0.15 |
| BM25 + lemas + stopwords | 0.25 | 0.25 | 0.25 |
| Híbrida RRF (denso + BM25 simple) | 0.22 | 0.22 | 0.18 |

### Contrastes: diferencia [IC 95 %], p Holm

| Contraste | 30% | 50% (principal) | 100% |
|---|---|---|---|
| **H1** BM25 + lemas + stopwords − BM25 simple | +0.063 [-0.006, +0.133], p = 0.547 | +0.063 [-0.006, +0.133], p = 0.547 | +0.096 [+0.038, +0.158], p = 0.047 |
| **H2a** Densa + párrafos (≤85 pal.) − Densa (baseline 300/50) | +0.132 [+0.052, +0.210], p = 0.047 | +0.132 [+0.052, +0.210], p = 0.047 | +0.157 [+0.079, +0.227], p = 0.012 |
| **H2b** Densa + ventana 64 (control) − Densa (baseline 300/50) | +0.140 [+0.060, +0.235], p = 0.027 | +0.107 [+0.046, +0.171], p = 0.041 | +0.024 [-0.051, +0.102], p = 1.000 |
| **H2c** Densa + párrafos (≤85 pal.) − Densa + ventana 64 (control) | -0.008 [-0.087, +0.076], p = 1.000 | +0.025 [-0.046, +0.101], p = 1.000 | +0.132 [+0.037, +0.236], p = 0.095 |
| **H3** BM25 simple − Densa (baseline 300/50) | -0.009 [-0.088, +0.069], p = 1.000 | -0.009 [-0.088, +0.069], p = 1.000 | -0.012 [-0.090, +0.065], p = 1.000 |
| **Hy1** Híbrida RRF (denso + BM25 simple) − Densa (baseline 300/50) | +0.032 [-0.021, +0.084], p = 1.000 | +0.032 [-0.021, +0.084], p = 1.000 | +0.015 [-0.030, +0.058], p = 1.000 |
| **Hy2** Híbrida RRF (denso + BM25 simple) − BM25 simple | +0.041 [-0.036, +0.117], p = 1.000 | +0.041 [-0.036, +0.117], p = 1.000 | +0.028 [-0.048, +0.100], p = 1.000 |

## Diagnóstico: oraciones de evidencia partidas por el chunking

Oraciones de evidencia distintas que **ningún** chunk del índice contiene enteras (de 153):

| Segmentación | Oraciones partidas |
|---|---|
| Densa (baseline 300/50) | 2 (1%) |
| Densa + párrafos (≤85 pal.) | 8 (5%) |
| Densa + ventana 64 (control) | 73 (48%) |

Vista B exigiendo la oración completa, pero permitiendo reunirla entre varios chunks recuperados (unión):

| Contraste | Diferencia [IC 95 %], p Holm |
|---|---|
| **H2a** Densa + párrafos (≤85 pal.) − Densa (baseline 300/50) | +0.157 [+0.079, +0.227], p = 0.012 |
| **H2b** Densa + ventana 64 (control) − Densa (baseline 300/50) | +0.042 [-0.025, +0.113], p = 1.000 |
| **H2c** Densa + párrafos (≤85 pal.) − Densa + ventana 64 (control) | +0.114 [+0.024, +0.213], p = 0.153 |

