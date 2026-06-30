from services.pdf_service import extract_text_from_pdf_url
from services.structure_service import extract_chapters
from services.chunking_service import create_chunks
from services.chroma_service import store_chunks
from services.content_service import save_manuscript_content
from services.content_service import update_job

def ingestion_agent(state):

    try:
        manuscript_id = state["manuscript_id"]
        file_url = state["file_url"]
        print(f"[INGESTION]" f"Processing {manuscript_id}")

        raw_text = extract_text_from_pdf_url(file_url)
        if not raw_text.strip():
            raise ValueError("No text Extracted")
        
        chapters = extract_chapters(raw_text)
        print(f"Detected "f"{len(chapters)} chapters")

        content_document_id = save_manuscript_content(manuscript_id, raw_text, chapters)

        chunks = create_chunks(chapters)
        print(f"Generated "f"{len(chunks)} chunks")

        collection_name = store_chunks(manuscript_id, chunks)
        print(f"Stored in "f"{collection_name}")
        
        update_job(state["job_id"], {"current_step": "ingestion"})
        return {
            "content_document_id": content_document_id,
            "vector_collection": collection_name,
            "workflow_status": "ingestion_completed"
        }
    except Exception as error:
        return {
            "workflow_status": "failed",
            "error": str(error)
        }
