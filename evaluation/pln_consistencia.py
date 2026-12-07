"""
pln_consistencia.py -- consistencia intra-anotador sobre unas preguntas re-anotadas a ciegas.

    python evaluation/pln_consistencia.py --preparar     # crea la copia en blanco (F2, C2, R1)
    python evaluation/pln_consistencia.py                # compara cuando ya este anotada

La anotacion original solo se lee; nunca se modifica.
"""

import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from evaluation.pln_metrics import OUT_DIR, parse_annotation

ORIGINAL = f"{OUT_DIR}/anotacion_evidencia.md"
COPIA = f"{OUT_DIR}/reanotacion.md"
PREGUNTAS = ["F2", "C2", "R1"]


def en_blanco(text: str, preguntas: list[str]) -> str:
    """Encabezado de reglas + los bloques pedidos, con todas las casillas desmarcadas."""
    head, *blocks = re.split(r"(?m)^(?=## )", text)
    chosen = [b for b in blocks if b[3:].split()[0] in preguntas]
    if len(chosen) != len(preguntas):
        raise SystemExit(f"No encontre todas las preguntas {preguntas} en {ORIGINAL}")
    body = "".join(chosen)
    body = re.sub(r"(?m)^(\|\s*\d+\s*\|\s*)\[[xX]\]", r"\1[ ]", body)
    body = re.sub(r"(\*\*Anotada:\*\*\s*)\[[xX]\]", r"\1[ ]", body)
    note = ("> **Re-anotación a ciegas** para medir tu consistencia. Usa las mismas reglas y **no abras la hoja "
            "original** hasta terminar.\n\n")
    return note + head + body


def kappa(a: set, b: set, n: int) -> float:
    """Kappa de Cohen para marcas binarias sobre n oraciones candidatas."""
    po = (n - len(a ^ b)) / n
    pa, pb = len(a) / n, len(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def comparar():
    orig, new = parse_annotation(ORIGINAL), parse_annotation(COPIA)
    done = [q for q in PREGUNTAS if new.get(q, {}).get("anotada")]
    if not done:
        raise SystemExit(f"Aun no hay preguntas marcadas como anotadas en {COPIA}")
    print("| Pregunta | Candidatas | Antes | Ahora | En ambas | Jaccard | Kappa |")
    print("|---|---|---|---|---|---|---|")
    all_a, all_b, total = set(), set(), 0
    for q in done:
        a, b, n = orig[q]["evidencia"], new[q]["evidencia"], orig[q]["filas"]
        jac = len(a & b) / len(a | b) if a | b else 1.0
        print(f"| {q} | {n} | {len(a)} | {len(b)} | {len(a & b)} | {jac:.2f} | {kappa(a, b, n):.2f} |")
        all_a |= {(q, s) for s in a}
        all_b |= {(q, s) for s in b}
        total += n
    jac = len(all_a & all_b) / len(all_a | all_b) if all_a | all_b else 1.0
    print(f"| **Total** | {total} | {len(all_a)} | {len(all_b)} | {len(all_a & all_b)} | {jac:.2f} | "
          f"{kappa(all_a, all_b, total):.2f} |")
    if len(done) < len(PREGUNTAS):
        print("\nFaltan por anotar:", ", ".join(q for q in PREGUNTAS if q not in done))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--preparar", action="store_true")
    if not ap.parse_args().preparar:
        return comparar()
    if os.path.exists(COPIA):
        raise SystemExit(f"{COPIA} ya existe; no la sobrescribo.")
    with open(ORIGINAL, encoding="utf-8") as f:
        text = en_blanco(f.read(), PREGUNTAS)
    with open(COPIA, "w", encoding="utf-8") as f:
        f.write(text)
    blank = parse_annotation(COPIA)
    for q in PREGUNTAS:
        print(f"{q}: {blank[q]['filas']} candidatas, {len(blank[q]['evidencia'])} marcadas, "
              f"anotada={blank[q]['anotada']}")
    print(f"-> {COPIA}")


if __name__ == "__main__":
    main()
