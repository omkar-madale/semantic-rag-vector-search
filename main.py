from app.dataset import DatasetLoader
from app.embeddings import EmbeddingService
from app.vector_store import VectorStore
from app.retriever import Retriever
from app.query_expander import MockGenerativeModel
from app.benchmark import RetrievalBenchmark


# Load dataset
documents = DatasetLoader.load_documents(
    "data/technical_docs.txt"
)

# Initialize embedding service
embedding_service = EmbeddingService()

# Generate embeddings
document_embeddings = embedding_service.embed_documents(documents)

# Create vector store
dimension = len(document_embeddings[0])

vector_store = VectorStore(dimension)

# Store documents
vector_store.add_documents(
    document_embeddings,
    documents
)

# Create retriever
retriever = Retriever(
    embedding_service,
    vector_store
)

# Mock query expansion model
query_expander = MockGenerativeModel()

# Benchmark engine
benchmark = RetrievalBenchmark(
    retriever,
    query_expander
)

# Test queries
queries = [
    "How does the system handle peak load?",
    "How is latency optimized?",
    "How does the platform recover from failures?"
]

# Run comparisons
for query in queries:

    comparison = benchmark.compare_strategies(query)

    print("\n" + "=" * 100)
    print(f"QUERY: {comparison['query']}")
    print("=" * 100)

    print("\nExpanded Query:")
    print(comparison["expanded_query"])

    # Strategy A
    print("\n--- Strategy A: Raw Vector Search ---\n")

    for idx, result in enumerate(comparison["strategy_a"], start=1):

        print(f"{idx}. Score: {result['score']:.4f}")

        print(result["document"])

        print("-" * 80)

    # Strategy B
    print("\n--- Strategy B: AI-Enhanced Retrieval ---\n")

    for idx, result in enumerate(comparison["strategy_b"], start=1):

        print(f"{idx}. Score: {result['score']:.4f}")

        print(result["document"])

        print("-" * 80)