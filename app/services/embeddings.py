
from sentence_transformers import SentenceTransformer


class EmbeddingService:
    """Generate numerical embeddings from text."""

    def __init__(
        self,
        model_name: str = "sentence-transformers/all-MiniLM-L6-v2",
    ) -> None:
        self.model = SentenceTransformer(model_name)

    def generate_embedding(self, text: str) -> list[float]:
        """Generate an embedding for a single text."""

        vector = self.model.encode(text)

        return vector.tolist()

    def generate_embeddings(
        self,
        texts: list[str],
    ) -> list[list[float]]:
        """Generate embeddings for multiple text chunks."""

        vectors = self.model.encode(texts)

        return vectors.tolist()


embedding_service = EmbeddingService()
