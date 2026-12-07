"""
pln_sensibilidad.py -- se sostienen las conclusiones si cambia el umbral de cobertura?

El protocolo dice que un chunk cubre una oracion de evidencia si contiene >= 50 % de sus palabras.
Aqui se repite la evaluacion HUMANA con otros umbrales, con las mismas corridas, la misma
anotacion y la misma estadistica de pln_metrics.py. El 50 % sigue siendo el analisis principal;
los demas umbrales son exploratorios. No modifica analisis.md ni metricas.json.

    python evaluation/pln_sensibilidad.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np

from evaluation.evidence import EvidenceIndex
from evaluation.pln_metrics import (LABEL, OUT_DIR, aggregate, budget_prefix, contrasts, distinct_chunks,
                                    human_metrics, parse_annotation, union_words)
from evaluation.pln_pool import CONFIGS, load_runs
from evaluation.schema import load_questions
from src.config import CHUNKERS, load_chunks_for, load_config

THRESHOLDS = (0.3, 0.5, 1.0)
VIEWS = {"A": "Vista A (k = 5)", "B": "Vista B (mismo contexto)"}


def diagnostico_corte(ev, annotation, qids, chunks_b) -> list[str]:
    """Por que importa el umbral: oraciones de evidencia que el chunking parte en dos, y la
    variante en la que la oracion puede completarse con la UNION de los chunks recuperados."""
    sids = sorted({s for q in qids for s in annotation[q]["evidencia"]})
    md = ["## Diagnóstico: oraciones de evidencia partidas por el chunking", "",
          f"Oraciones de evidencia distintas que **ningún** chunk del índice contiene enteras (de {len(sids)}):", "",
          "| Segmentación | Oraciones partidas |", "|---|---|"]
    for cfg in ("cosine", "cosine_paragraph", "cosine_fixed64"):
        c = load_config(f"configs/{cfg}.yaml")
        spans: dict[str, list] = {}
        for ch in load_chunks_for(c, CHUNKERS[c.chunking](c)):
            spans.setdefault(ev.canon.get(ch.fuente, ch.fuente), []).append((ch.inicio_palabra, ch.fin_palabra))
        cut = sum(not any(a <= ev.by_id[s].inicio and b >= ev.by_id[s].fin for a, b in spans[ev.by_id[s].articulo])
                  for s in sids)
        md.append(f"| {LABEL[cfg]} | {cut} ({cut / len(sids):.0%}) |")

    per_q = {c: {} for c in CONFIGS}
    for cfg in CONFIGS:
        for q in qids:
            words: dict[str, set] = {}
            for ch in chunks_b[cfg][q]:
                art, i0, i1 = ev.chunk_key(ch)
                words.setdefault(art, set()).update(range(i0, i1))
            full = [set(range(ev.by_id[s].inicio, ev.by_id[s].fin)) <= words.get(ev.by_id[s].articulo, set())
                    for s in annotation[q]["evidencia"]]
            per_q[cfg][q] = {"recall": float(np.mean(full))}
    md += ["", "Vista B exigiendo la oración completa, pero permitiendo reunirla entre varios chunks recuperados "
           "(unión):", "", "| Contraste | Diferencia [IC 95 %], p Holm |", "|---|---|"]
    for r in contrasts(per_q, "recall", qids):
        if r["id"].startswith("H2"):
            md.append(f"| **{r['id']}** {LABEL[r['a']]} − {LABEL[r['b']]} | {r['diff']:+.3f} "
                      f"[{r['lo']:+.3f}, {r['hi']:+.3f}], p = {r['p_holm']:.3f} |")
    return md + [""]


def main():
    qs = load_questions("evaluation/questions.json")
    nontrap = [q for q in qs if not q.is_trap]
    annotation = parse_annotation(f"{OUT_DIR}/anotacion_evidencia.md")
    qids = [q.id for q in nontrap if annotation.get(q.id, {}).get("anotada") and annotation[q.id]["evidencia"]]
    runs = load_runs(f"{OUT_DIR}/run1")
    deep = load_runs(f"{OUT_DIR}/run1_deep")
    ev = EvidenceIndex()
    budget = int(np.median([union_words(distinct_chunks(runs["cosine"][q.id], ev)[0], ev) for q in nontrap]))

    # Los chunks entregados no dependen del umbral; solo lo que cuentan como cubierto.
    chunks = {v: {c: {} for c in CONFIGS} for v in VIEWS}
    for cfg in CONFIGS:
        for q in qids:
            chunks["A"][cfg][q] = distinct_chunks(runs[cfg][q], ev)[0]
            ranked = distinct_chunks((deep.get(cfg) or runs[cfg])[q], ev)[0]
            chunks["B"][cfg][q] = budget_prefix(ranked, budget, ev)

    recall, tests = {}, {}
    for t in THRESHOLDS:
        ev.min_cover = t
        for v in VIEWS:
            per_q = {c: {q: human_metrics(chunks[v][c][q], annotation[q]["evidencia"], ev) for q in qids}
                     for c in CONFIGS}
            recall[t, v] = aggregate(per_q, [("recall", "Recall")], qids)
            tests[t, v] = {r["id"]: r for r in contrasts(per_q, "recall", qids)}

    cols = [f"{t:.0%}" + (" (principal)" if t == 0.5 else "") for t in THRESHOLDS]
    md = ["# Sensibilidad al umbral de cobertura", "",
          f"_Generado por `evaluation/pln_sensibilidad.py`. n = {len(qids)} preguntas; presupuesto de la Vista B = "
          f"{budget} palabras. Umbral = fracción mínima de las palabras de una oración que **un mismo chunk** debe "
          "contener para cubrirla. Solo el 50 % es el análisis planeado; los demás son exploratorios._", ""]
    for v, title in VIEWS.items():
        md += [f"## {title}", "", "### Recall de evidencia (media)", "",
               "| Configuración | " + " | ".join(cols) + " |", "|---|" + "---|" * len(cols)]
        for c in CONFIGS:
            md.append(f"| {LABEL[c]} | " + " | ".join(f"{recall[t, v][c, 'recall'][0]:.2f}" for t in THRESHOLDS) + " |")
        md += ["", "### Contrastes: diferencia [IC 95 %], p Holm", "",
               "| Contraste | " + " | ".join(cols) + " |", "|---|" + "---|" * len(cols)]
        for cid in tests[0.5, v]:
            cells = []
            for t in THRESHOLDS:
                r = tests[t, v][cid]
                cells.append(f"{r['diff']:+.3f} [{r['lo']:+.3f}, {r['hi']:+.3f}], p = {r['p_holm']:.3f}")
            r = tests[0.5, v][cid]
            md.append(f"| **{cid}** {LABEL[r['a']]} − {LABEL[r['b']]} | " + " | ".join(cells) + " |")
        md += [""]

    md += diagnostico_corte(ev, annotation, qids, chunks["B"])

    out = f"{OUT_DIR}/sensibilidad.md"
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print("\n".join(md))
    print(f"-> {out}")


if __name__ == "__main__":
    main()
