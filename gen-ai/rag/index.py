import os
import time
from pathlib import Path

from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

pdf_path = Path(__file__).parent / "PDF-Guide-Node-Andrew-Mead-v3.pdf"

loader = PyPDFLoader(file_path=pdf_path)

docs = loader.load()

# split the docs into smaller chunks
text_splitter = RecursiveCharacterTextSplitter(
  chunk_size=1000,
  chunk_overlap=400
)

chunks = text_splitter.split_documents(documents=docs)

# vector Embaeddings
embedding_model = GoogleGenerativeAIEmbeddings(
    api_key=os.getenv("GEMINI_API_KEY"),
    model="gemini-embedding-2-preview",
)

batch_size = 50
vector_store = QdrantVectorStore.from_documents(
   documents=chunks[:batch_size],
    embedding=embedding_model,
    url="http://localhost:6333",
    collection_name="learning_rag",
)

for i in range(batch_size, len(chunks), batch_size):
    print(f"Waiting 60s before batch {i // batch_size + 1}...")
    time.sleep(60)
    vector_store.add_documents(chunks[i : i + batch_size])

print("indexing......")