from app.dataset import DatasetLoader
from app.embeddings import EmbeddingService
from app.vector_store import VectorStore
from app.retriever import Retriever


def test_retrieval_pipeline():

    documents = DatasetLoader.load_documents(
        "data/technical_docs.txt"
    )

    embedding_service = EmbeddingService()

    embeddings = embedding_service.embed_documents(documents)

    vector_store = VectorStore(len(embeddings[0]))

    vector_store.add_documents(
        embeddings,
        documents
    )

    retriever = Retriever(
        embedding_service,
        vector_store
    )

    results = retriever.retrieve(
        "How does the system handle peak load?"
    )

    assert len(results) > 0

    assert "document" in results[0]

    assert "score" in results[0]