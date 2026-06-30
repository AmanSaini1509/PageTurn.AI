from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
import os
from dotenv import load_dotenv
load_dotenv()

persist_dir = os.getenv("CHROMA_DB_DIR")

embedding_model = HuggingFaceEmbeddings(
    model_name = "all-MiniLM-L6-v2"
)

def store_chunks(manuscript_id: str, chunks: list):
    collection_name = (f"manuscript_{manuscript_id}")
    vector_db = Chroma(
        collection_name= collection_name,
        embedding_function= embedding_model,
        persist_directory= persist_dir
    )

    vector_db.add_texts(
        texts= [chunk["text"] for chunk in chunks],
        metadatas= [{
            "manuscript_id": manuscript_id,
            "chapter_title": chunk["chapter_title"],
            "chapter_index": chunk["chapter_index"],
            "chunk_index": chunk["chunk_index"]
        } for chunk in chunks]
    )

    return collection_name