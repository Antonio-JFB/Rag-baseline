"""
Pruebas con resultado conocido del reranking en dos etapas (Configuracion 4). Usan un
cross-encoder falso, asi que no descargan ningun modelo ni necesitan Ollama.

    python evaluation/test_rerank.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.config import POSTPROCESSORS, PipelineConfig, load_config
from src.interfaces import BaseGenerator, BaseRetriever, Chunk, GenerationResult, RetrievedChunk
from src.pipeline import RAGPipeline
from src.postprocessors import CrossEncoderReranker, NoOpPostprocessor

fails = 0


def check(name, cond, detail=""):
    global fails
    print(("OK   " if cond else "FALLA"), name, detail)
    fails += 0 if cond else 1


def chunk(i: int, texto: str) -> Chunk:
    return Chunk(id=f"c{i}", texto=texto, fuente="T", inicio_palabra=0, fin_palabra=1, num_palabras=1)


class FakeRetriever(BaseRetriever):
    """Devuelve c0, c1, ... en ese orden y recuerda cuantos le pidieron."""

    def __init__(self, n: int):
        self.chunks = [chunk(i, f"texto {i}") for i in range(n)]
        self.pedidos = []

    def build_index(self, chunks):
        pass

    def retrieve(self, query, top_k):
        self.pedidos.append(top_k)
        return [RetrievedChunk(chunk=c, score=1.0 - i / 100) for i, c in enumerate(self.chunks[:top_k])]


class FakeCrossEncoder:
    """Califica mas alto los chunks con numero mas grande: invierte el orden del retriever."""

    def predict(self, pares, **kwargs):
        return [float(texto.split()[-1]) for _, texto in pares]


class FakeGenerator(BaseGenerator):
    def generate(self, query, resultados):
        return GenerationResult(respuesta="", prompt="", latency_s=0.0)


def pipeline(post, fetch_k=None, n=30):
    return RAGPipeline(None, FakeRetriever(n), post, FakeGenerator(), top_k=5, fetch_k=fetch_k)


# --- sin postprocesador: identico al baseline ---------------------------------------
p = pipeline(NoOpPostprocessor())
res, _ = p.retrieve("q")
check("NoOp sin fetch_k: pide top_k al retriever", p.retriever.pedidos == [5], str(p.retriever.pedidos))
check("NoOp sin fetch_k: mismo orden del retriever", [r.chunk.id for r in res] == ["c0", "c1", "c2", "c3", "c4"])

# --- reranker ---------------------------------------------------------------------------
rr = CrossEncoderReranker(model="falso")
rr._model = FakeCrossEncoder()
p = pipeline(rr, fetch_k=20)
res, _ = p.retrieve("q")
check("reranker: pide fetch_k = 20 candidatos", p.retriever.pedidos == [20], str(p.retriever.pedidos))
check("reranker: devuelve solo top_k = 5", len(res) == 5, str(len(res)))
check("reranker: los 5 mejores segun el cross-encoder (c19..c15)",
      [r.chunk.id for r in res] == ["c19", "c18", "c17", "c16", "c15"], str([r.chunk.id for r in res]))
check("reranker: el puntaje es el del cross-encoder", res[0].score == 19.0, str(res[0].score))

res = p.answer("q").retrieved
check("answer() usa el mismo camino que retrieve()", [r.chunk.id for r in res][0] == "c19")

p = pipeline(rr, fetch_k=20)
res, _ = p.retrieve("q", top_k=50)
check("top_k mayor que fetch_k: se piden top_k candidatos", p.retriever.pedidos == [50], str(p.retriever.pedidos))

check("reranker: lista vacia no llama al modelo", rr.process("q", []) == [])

# --- configuracion ----------------------------------------------------------------------
base = PipelineConfig(nombre="x", retriever="cosine")
check("config por omision: sin postprocesador ni fetch_k", base.postprocessor == "none" and base.fetch_k is None)
check("registro: 'none' construye NoOp", isinstance(POSTPROCESSORS["none"](base), NoOpPostprocessor))
cfg = load_config("configs/cosine_rerank.yaml")
post = POSTPROCESSORS[cfg.postprocessor](cfg)
check("cosine_rerank.yaml: cross-encoder, fetch_k 20, top_k 5",
      isinstance(post, CrossEncoderReranker) and cfg.fetch_k == 20 and cfg.top_k == 5)
check("construir el reranker no descarga el modelo", post._model is None)

print("\nTODO OK" if not fails else f"\n{fails} PRUEBAS FALLARON")
sys.exit(1 if fails else 0)
