from typing import Annotated

from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_core.tools import tool
from langchain_experimental.utilities import PythonREPL
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from dotenv import load_dotenv, find_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from langchain.tools import tool as langchain_tool

_ = load_dotenv(find_dotenv())  # read local .env file

tavily_tool = TavilySearchResults(max_results=5)

# Warning: This executes code locally, which can be unsafe when not sandboxed

repl_tool = PythonREPL()


@tool
def python_repl(
    code: Annotated[str, "The python code to execute to generate your chart."],
):
    """Use this to execute python code. If you want to see the output of a value,
    you should print it out with `print(...)`. This is visible to the user."""
    try:
        result = repl_tool.run(code)
    except BaseException as e:
        return f"Failed to execute. Error: {repr(e)}"
    result_str = f"Successfully executed:\n```python\n{code}\n```\nStdout: {result}"
    return (
        result_str + "\n\nIf you have completed all tasks, respond with FINAL ANSWER."
    )

# Wikipedia tool
wikipedia_tool = WikipediaQueryRun(
    api_wrapper=WikipediaAPIWrapper(
        top_k_results=2,  # Vrátí max 2 články
        doc_content_chars_max=500  # Max 500 znaků z každého článku
    )
)

# Qdrant setup
qdrant_client = QdrantClient(url="http://localhost:6333")
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
# Global vector store (bude se inicializovat při nahrání PDF)
vector_store = None

@langchain_tool
def load_pdf(file_path: str) -> str:
    """Load a PDF file and index it into Qdrant for RAG queries."""
    global vector_store

    try:
        # Load PDF
        loader = PyPDFLoader(file_path)
        documents = loader.load()

        # Split into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        chunks = text_splitter.split_documents(documents)

        # Store in Qdrant
        vector_store = QdrantVectorStore.from_documents(
            documents=chunks,
            embedding=embeddings,
            url="http://localhost:6333",
            collection_name="pdf_documents",
            force_recreate=True  # Smaže starou kolekci
        )

        return f"Successfully loaded and indexed {len(chunks)} chunks from {file_path}"
    except Exception as e:
        return f"Error loading PDF: {str(e)}"

@langchain_tool
def query_pdf(question: str) -> str:
    """Query the loaded PDF documents using RAG."""
    global vector_store

    if vector_store is None:
        return "No PDF loaded. Please load a PDF first using load_pdf tool."

    try:
        # Retrieve relevant chunks
        retriever = vector_store.as_retriever(search_kwargs={"k": 3})
        docs = retriever.get_relevant_documents(question)

        # Format results
        context = "\n\n".join([doc.page_content for doc in docs])
        return f"Relevant information:\n{context}"
    except Exception as e:
        return f"Error querying PDF: {str(e)}"


tools = [tavily_tool, python_repl]
