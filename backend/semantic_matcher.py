
import os

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


MODEL_NAME = os.getenv(
    "SEMANTIC_MODEL_NAME",
    "all-MiniLM-L6-v2"
)

SIMILARITY_THRESHOLD = float(
    os.getenv("SEMANTIC_SIMILARITY_THRESHOLD", "0.60")
)


class LocalSemanticMatcher:
    _model = None

    def __init__(self):
        if LocalSemanticMatcher._model is None:
            LocalSemanticMatcher._model = SentenceTransformer(MODEL_NAME)

        self.model = LocalSemanticMatcher._model

    def calculate_similarity(
        self,
        text_a: str,
        text_b: str
    ) -> float:
        if not text_a or not text_b:
            return 0.0

        embeddings = self.model.encode(
            [text_a, text_b],
            convert_to_numpy=True
        )

        similarity = cosine_similarity(
            [embeddings[0]],
            [embeddings[1]]
        )[0][0]

        return round(float(similarity), 4)

    def calculate_similarities(
        self,
        source_text: str,
        candidate_texts: list[str]
    ) -> list[float]:
        if not source_text or not candidate_texts:
            return []

        valid_indices = [
            index
            for index, text in enumerate(candidate_texts)
            if text
        ]

        if not valid_indices:
            return [0.0] * len(candidate_texts)

        valid_texts = [
            candidate_texts[index]
            for index in valid_indices
        ]

        embeddings = self.model.encode(
            [source_text] + valid_texts,
            convert_to_numpy=True
        )

        similarities = cosine_similarity(
            [embeddings[0]],
            embeddings[1:]
        )[0]

        results = [0.0] * len(candidate_texts)

        for index, similarity in zip(valid_indices, similarities):
            results[index] = round(float(similarity), 4)

        return results

    def is_match(
        self,
        text_a: str,
        text_b: str,
        threshold: float = SIMILARITY_THRESHOLD
    ) -> bool:
        similarity = self.calculate_similarity(text_a, text_b)
        return similarity >= threshold
