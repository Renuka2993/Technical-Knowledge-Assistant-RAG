from pathlib import Path

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


PROJECT_ROOT = Path(__file__).resolve().parent.parent

VECTOR_DB_PATH = PROJECT_ROOT / "vector_db"


embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


vector_store = Chroma(
    persist_directory=str(VECTOR_DB_PATH),
    embedding_function=embedding_model
)


queries = [
    "What is Git?",
    "Explain merge conflicts",
    "What is git rebase?",
    "Explain Git branching",
    "What is the working directory?"
]


for query in queries:
    print("\n\nQUERY:", query)

    results = vector_store.similarity_search_with_relevance_scores(
        query,
        k=5
    )

    for doc, score in results[:3]:
        print(
            round(score,3),
            "Page:",
            doc.metadata.get("page")
        )


results = vector_store.similarity_search_with_relevance_scores(
    query,
    k=5
)


for i, (doc, score) in enumerate(results, 1):

    print(f"\nResult {i}")
    print("=" * 50)

    print("Score:", round(score, 3))
    print("Page:", doc.metadata.get("page"))
    print("Source:", doc.metadata.get("source_file"))

    print("\nContent:")
    print(doc.page_content[:300])

    print("-" * 50)