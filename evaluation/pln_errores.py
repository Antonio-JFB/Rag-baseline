"""
pln_errores.py -- diagnosticos cuantitativos para el analisis de errores del experimento de PLN
(Vista A, k = 5, anotacion original). Solo lee; no escribe archivos.

    python evaluation/pln_errores.py

Imprime:
  1. Truncado del modelo de embeddings: en los chunks del baseline que contienen evidencia, cuantos
     recupera la densa segun la evidencia caiga en la parte que el modelo lee (primeros 128 tokens) o
     solo en la parte truncada. BM25 lee el chunk completo y sirve de control.
  2. Evidencia que ninguna configuracion recupera y complementariedad entre metodos.
  3. Balance de las preguntas comparativas: chunks por articulo de cada entidad.
  4. Frecuencia documental (df) e IDF de terminos clave de las consultas.
"""

import collections
import math
import os
import re
import statistics as st
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from evaluation.evidence import EvidenceIndex
from evaluation.pln_metrics import OUT_DIR, distinct_chunks, parse_annotation
from evaluation.pln_pool import EMBED_MODEL, load_runs
from evaluation.schema import load_questions
from src.pipeline import load_chunks

MAX_TOKENS = 126  # 128 del modelo menos [CLS] y [SEP]
COMPARATIVAS = {"V1": ("Civilización maya", "Cultura olmeca"), "V2": ("Pancho Villa", "Emiliano Zapata")}
TERMINOS = ["mayas", "olmecas", "villa", "zapata", "emperador", "tlatoani", "grito", "dolores",
            "causas", "revolución", "presidente", "presidenta"]


def palabras_visibles(texto: str, tok) -> int:
    """Cuantas palabras (split por espacios) del chunk caben en los primeros MAX_TOKENS tokens."""
    enc = tok(texto.split(), is_split_into_words=True, add_special_tokens=False)
    vis = [w for w in enc.word_ids()[:MAX_TOKENS] if w is not None]
    return max(vis) + 1 if vis else 0


def main():
    from transformers import AutoTokenizer
    from transformers.utils import logging as hf_logging
    hf_logging.set_verbosity_error()

    ev = EvidenceIndex()
    runs = load_runs(f"{OUT_DIR}/run1")
    ann = parse_annotation(f"{OUT_DIR}/anotacion_evidencia.md")
    qs = [q for q in load_questions("evaluation/questions.json") if not q.is_trap]
    chunks = load_chunks()
    top = {(cfg, q.id): distinct_chunks(runs[cfg][q.id], ev)[0] for cfg in runs for q in qs}

    # 1. Truncado ------------------------------------------------------------------------------
    tok = AutoTokenizer.from_pretrained(f"sentence-transformers/{EMBED_MODEL}")
    visibles, cuenta = {}, {cfg: collections.Counter() for cfg in ("cosine", "bm25")}
    for q in qs:
        evid = ann[q.id]["evidencia"]
        keys = {cfg: {ev.chunk_key(c) for c in top[(cfg, q.id)]} for cfg in cuenta}
        for ch in chunks:
            d = ch.model_dump()
            sents = [s for s in evid if ev.covered(d, s)]
            if not sents:
                continue
            if ch.id not in visibles:
                visibles[ch.id] = palabras_visibles(ch.texto, tok)
            corte = d["inicio_palabra"] + visibles[ch.id]
            visible = any(ev.by_id[s].inicio < corte for s in sents)
            for cfg in cuenta:
                cuenta[cfg][(visible, ev.chunk_key(d) in keys[cfg])] += 1
    print("## 1. Truncado (chunks del baseline con evidencia)")
    print(f"Palabras que el modelo lee por chunk de 300: mediana {st.median(visibles.values()):.0f}")
    for cfg, c in cuenta.items():
        for vis in (True, False):
            n = c[(vis, True)] + c[(vis, False)]
            etiqueta = "evidencia en la parte leída  " if vis else "evidencia solo en la truncada"
            print(f"  {cfg:7} {etiqueta}: {c[(vis, True)]}/{n} en el top-5 ({c[(vis, True)] / n:.1%})")

    # 2. Evidencia nunca recuperada y complementariedad ------------------------------------------
    total = nunca = 0
    union, mejor, n_art = [], [], []
    solo_d = solo_l = ambas = 0
    for q in qs:
        evid = ann[q.id]["evidencia"]
        total += len(evid)
        n_art.append(len({ev.by_id[s].articulo for s in evid}))
        cov = {cfg: {s for s in evid if any(ev.covered(c, s) for c in top[(cfg, q.id)])} for cfg in runs}
        u = set().union(*cov.values())
        nunca += len(evid - u)
        union.append(len(u) / len(evid))
        mejor.append(max(len(v) for v in cov.values()) / len(evid))
        d, l = cov["cosine"], cov["bm25_lemma"]
        solo_d, solo_l, ambas = solo_d + len(d - l), solo_l + len(l - d), ambas + len(d & l)
    print("\n## 2. Cobertura conjunta")
    print(f"  Oraciones de evidencia: {total}; ninguna configuración recupera {nunca} ({nunca / total:.0%})")
    print(f"  Artículos con evidencia por pregunta: mediana {st.median(n_art)}")
    print(f"  Recall de la unión de las 6: {st.mean(union):.2f}; mejor configuración por pregunta: {st.mean(mejor):.2f}")
    print(f"  Densa baseline vs BM25 + lemas: solo densa {solo_d}, solo lemas {solo_l}, ambas {ambas}")

    # 3. Comparativas --------------------------------------------------------------------------
    print("\n## 3. Comparativas: chunks del top-5 por entidad")
    for qid, (a, b) in COMPARATIVAS.items():
        for cfg in runs:
            arts = collections.Counter(ev.chunk_key(c)[0] for c in top[(cfg, qid)])
            print(f"  {qid} {cfg:17} {a}: {arts[a]}  {b}: {arts[b]}")

    # 4. IDF -----------------------------------------------------------------------------------
    print(f"\n## 4. Frecuencia documental sobre {len(chunks)} chunks del baseline")
    n = len(chunks)
    for w in TERMINOS:
        df = sum(1 for c in chunks if re.search(rf"\b{w}\b", c.texto.lower()))
        print(f"  {w:11} df = {df:4}  idf = {math.log((n - df + 0.5) / (df + 0.5) + 1):.2f}")


if __name__ == "__main__":
    main()
