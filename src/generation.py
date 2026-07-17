import sys
import langchain

print("Python:", sys.executable)
print("LangChain:", langchain.__version__)
print("LangChain location:", langchain.__file__)


from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain

from src.retrieval import get_retriever

from dotenv import load_dotenv
import os


# Load environment variables
load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")


# Load LLM
llm = ChatGroq(
    groq_api_key=groq_api_key,
    model_name="llama-3.3-70b-versatile",
    temperature=0
)


# Load retriever
retriever = get_retriever()


# Create prompt
prompt = ChatPromptTemplate.from_template(
"""
You are an AI Technical Knowledge Assistant specializing in Python and Git.

Answer the user's question using ONLY the provided context.

Rules:
- If the question is a greeting, respond politely.
- Use only the information available in the context.
- Do not add information that is not present in the context.
- If the answer is not available in the context, reply:
  "I couldn't find the answer in the provided documents."
- Do not mention the context or documents in your answer.

Answer Style:
- Explain in a simple, beginner-friendly manner.
- Start with a short definition whenever appropriate.
- Organize the answer using bullet points.
- Include examples or code snippets only if they are present in the context.
- Only include sections that are relevant to the question.
- Do not create empty sections or write phrases like "No information available."
- Keep the answer clear, concise, and well organized.
Context:
{context}

Question:
{input}

Answer:
"""
)

# Create document chain
document_chain = create_stuff_documents_chain(
    llm,
    prompt
)


# Create retrieval chain
retrieval_chain = create_retrieval_chain(
    retriever,
    document_chain
)

# Testing
if __name__ == "__main__":

    response = retrieval_chain.invoke(
        {
            "input": "What is Git?"
        }
    )


    # Print Generated Answer
    print("Answer:")
    print(response["answer"])


    # Print Retrieved Chunks (for debugging)
    print("\nRetrieved Context:\n")


    for i, doc in enumerate(response["context"], 1):

        print(f"Chunk {i}")
        print("-" * 50)

        print(doc.page_content[:200])

        print("Page:", doc.metadata.get("page"))
        print("Source:", doc.metadata.get("source_file"))

        print("-" * 50)