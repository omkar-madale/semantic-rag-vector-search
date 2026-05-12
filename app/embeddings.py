from sentence_transformers import SentenceTransformer


class EmbeddingService:

    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def embed(self, text: str):

        embedding = self.model.encode(text)

        return embedding

    def embed_documents(self, documents: list):

        embeddings = self.model.encode(documents)

        return embeddings