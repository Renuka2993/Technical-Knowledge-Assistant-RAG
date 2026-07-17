from pathlib import Path

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Vector database path
VECTOR_DB_PATH = PROJECT_ROOT / "vector_db"

def get_retriever():

    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = Chroma(
        persist_directory=str(VECTOR_DB_PATH),
        embedding_function=embedding_model
    )

    #print("Vector DB Path:", VECTOR_DB_PATH)
    #print("Total documents in Vector DB:", vector_store._collection.count())

    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={
            "k":4,
        }
    )
    return retriever


# To test
if __name__ == "__main__":
    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = Chroma(
        persist_directory=str(VECTOR_DB_PATH),
        embedding_function=embedding_model
    )

    docs = vector_store.similarity_search("What is class?", k=3)

    print("Retrieved:", len(docs))

    for i, doc in enumerate(docs, 1):
        print("=" * 80)
        print(doc.page_content)