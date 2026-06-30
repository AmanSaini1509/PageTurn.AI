from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
import os
from dotenv import load_dotenv
load_dotenv()

persist_dir = os.getenv("CHROMA_DB_DIR")

embedding_model = HuggingFaceEmbeddings(
    model_name = "all-MiniLM-L6-v2"
)

def get_retriever(collection_name: str):
    vector_db = Chroma(
        collection_name=collection_name,
        persist_directory=persist_dir,
        embedding_function=embedding_model
    )

    return vector_db.as_retriever(
        search_kwargs = {"k": 10}
    )