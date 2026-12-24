import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from openai import OpenAI

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)


# vector Embaeddings
embedding_model = GoogleGenerativeAIEmbeddings(
    api_key=os.getenv("GEMINI_API_KEY"),
    model="gemini-embedding-2-preview",
)


vector_db = QdrantVectorStore.from_existing_collection(
    collection_name="learning_rag",
    embedding=embedding_model,
    url="http://localhost:6333",
)


def process_query(query: str):
    print("Search chunks", query)
    search_results = vector_db.similarity_search(query=query)

    context = "\n\n\n".join(
        [
            f"Page content: {result.page_content}\nPage number:{result.metadata["page_label"]}\nFile Location: {result.metadata['source']}"
            for result in search_results
        ]
    )
    system_prompt = f"""
    you are a helpfull AI Assistent who answeres user query base on then available context retrived form PDF file along with page_contents and page number.
    
    you should only ans then user based on then following context and navigate then user to open then right page number to know more
    
    context:
    {context}
    """

    response = client.chat.completions.create(
        model="gemini-3.5-flash-lite",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": query},
        ],
    )

    print(f"Reponse", response.choices[0].message.content)

    return response.choices[0].message.content
