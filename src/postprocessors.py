"""Implementaciones de BasePostprocessor.

El pipeline recupera fetch_k candidatos, se los pasa al postprocesador y despues
se queda con los top_k primeros. Un postprocesador solo reordena o filtra: no
recorta a top_k."""

from src.interfaces import BasePostprocessor, RetrievedChunk


class NoOpPostprocessor(BasePostprocessor):
    """Identidad -- igual que el baseline actual (sin reranking ni filtrado)."""

    def process(self, query: str, resultados: list[RetrievedChunk]) -> list[RetrievedChunk]:
        return resultados


class CrossEncoderReranker(BasePostprocessor):
    """Reranking en dos etapas (Configuracion 4 del RFC). Un cross-encoder es un
    transformer que lee la pregunta y el chunk juntos y devuelve una calificacion
    de relevancia; es mas preciso que comparar vectores por separado, pero mas
    lento, por eso solo se aplica a los fetch_k candidatos del retriever.

    El puntaje devuelto es el del cross-encoder (sin acotar): no es comparable con
    el de coseno, BM25 ni RRF. El modelo se carga al primer uso, no al construir
    el pipeline."""

    def __init__(self, model: str, max_length: int = 512, batch_size: int = 16):
        self.model_name = model
        self.max_length = max_length
        self.batch_size = batch_size
        self._model = None

    @property
    def model(self):
        if self._model is None:
            from sentence_transformers import CrossEncoder
            self._model = CrossEncoder(self.model_name, max_length=self.max_length)
        return self._model

    def process(self, query: str, resultados: list[RetrievedChunk]) -> list[RetrievedChunk]:
        if not resultados:
            return resultados
        scores = self.model.predict(
            [(query, r.chunk.texto) for r in resultados],
            batch_size=self.batch_size, show_progress_bar=False,
        )
        # sorted es estable: ante empate se conserva el orden del retriever.
        orden = sorted(zip(resultados, scores), key=lambda par: -float(par[1]))
        return [RetrievedChunk(chunk=r.chunk, score=float(s)) for r, s in orden]
