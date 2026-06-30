import tempfile
import requests
from pypdf import PdfReader

def extract_text_from_pdf_url(file_url: str) -> str:
    """
    Download PDF from cloudinary and extract text.
    """

    response = requests.get(file_url, timeout=60)
    response.raise_for_status()

    with tempfile.NamedTemporaryFile(
        suffix= ".pdf",
        delete= True
    ) as temp_file:
        temp_file.write(response.content)
        temp_file.flush()

        reader = PdfReader(temp_file.name)

        pages = []

        for page in reader.pages:
            text = page.extract_text()

            if text:
                pages.append(text)

        return "\n".join(pages)