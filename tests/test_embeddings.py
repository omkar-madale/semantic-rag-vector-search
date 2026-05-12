from app.embeddings import EmbeddingService


def test_embedding_generation():

    embedding_service = EmbeddingService()

    vector = embedding_service.embed("hello world")

    assert vector is not None

    assert len(vector) > 0