"""Hybrid retrieval over heterogeneous municipal sources.

Two signals are combined: BM25 (lexical, good for route codes, zone names and
numbers) and character-trigram overlap (fuzzy, survives inflection and OCR noise
in Albanian/Serbian/Macedonian text).

This file deliberately depends on nothing but the standard library so the code
stays reproducible. For production, replace the trigram signal with a
multilingual dense encoder (e.g. bge-m3) plus a cross-encoder reranker -- the
`search()` contract stays the same.
"""

import math
import re
from collections import Counter
from dataclasses import dataclass, field

_TOKEN = re.compile(r"[0-9a-zA-Z\u00C0-\u024F]+")

# Minimal stopword list. A question made only of these must not retrieve anything.
STOPWORDS = frozenset(
    "a an and are as at be between by did do does for from how in is it of on "
    "or that the these this those to was were what when where which who why "
    "with".split()
)


def tokenize(text: str) -> list[str]:
    return [t.lower() for t in _TOKEN.findall(text)]


@dataclass
class Chunk:
    source_id: str
    locator: str
    text: str
    as_of: str = ""
    unit: str = ""
    meta: dict = field(default_factory=dict)


class HybridRetriever:
    def __init__(
        self,
        chunks: list[Chunk],
        k1: float = 1.5,
        b: float = 0.75,
        lexical_weight: float = 0.65,
    ) -> None:
        self.chunks = list(chunks)
        self.k1 = k1
        self.b = b
        self.lexical_weight = lexical_weight
        self._tokens = [tokenize(c.text) for c in self.chunks]
        self._tf = [Counter(t) for t in self._tokens]
        self._len = [len(t) for t in self._tokens]
        self._n = len(self.chunks)
        self._avgdl = (sum(self._len) / self._n) if self._n else 0.0
        self._df: Counter = Counter()
        for terms in self._tokens:
            self._df.update(set(terms))

    def _idf(self, term: str) -> float:
        df = self._df.get(term, 0)
        return math.log(1 + (self._n - df + 0.5) / (df + 0.5))

    def _bm25(self, i: int, query_terms: list[str]) -> float:
        if self._avgdl == 0:
            return 0.0
        score = 0.0
        tf = self._tf[i]
        dl = self._len[i]
        for term in query_terms:
            f = tf.get(term, 0)
            if not f:
                continue
            denom = f + self.k1 * (1 - self.b + self.b * dl / self._avgdl)
            score += self._idf(term) * (f * (self.k1 + 1)) / denom
        return score

    @staticmethod
    def _trigrams(text: str) -> set[str]:
        joined = "".join(tokenize(text))
        if len(joined) < 3:
            return {joined} if joined else set()
        return {joined[i : i + 3] for i in range(len(joined) - 2)}

    def search(
        self, query: str, filters: dict | None = None, k: int = 5
    ) -> list[tuple[Chunk, float]]:
        query_terms = tokenize(query)
        if not query_terms:
            return []
        content_terms = [t for t in query_terms if t not in STOPWORDS]
        if not content_terms:
            return []
        q_tri = self._trigrams(query)
        raw: list[tuple[int, float, float]] = []
        for i, chunk in enumerate(self.chunks):
            if filters and any(
                chunk.meta.get(key) != value for key, value in filters.items()
            ):
                continue
            # Hard gate: at least one content word of the question must appear in
            # the chunk, otherwise a stopword alone can make an unrelated source win.
            if not any(term in self._tf[i] for term in content_terms):
                continue
            bm25 = self._bm25(i, content_terms)
            c_tri = self._trigrams(chunk.text)
            union = q_tri | c_tri
            jaccard = (len(q_tri & c_tri) / len(union)) if union else 0.0
            raw.append((i, bm25, jaccard))
        if not raw:
            return []
        max_bm25 = max(r[1] for r in raw) or 1.0
        scored = [
            (
                self.chunks[i],
                self.lexical_weight * (bm25 / max_bm25)
                + (1 - self.lexical_weight) * jaccard,
            )
            for i, bm25, jaccard in raw
        ]
        scored.sort(key=lambda pair: pair[1], reverse=True)
        return scored[:k]
