from pypdf import PdfReader
from langchain_core.documents import Document


def load_pdf(file_path):

    reader = PdfReader(file_path)

    documents = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""

        if text.strip():

            document = Document(
                page_content=text,
                metadata={
                    "source": file_path,
                    "page": page_number
                }
            )

            documents.append(document)

    if not documents:
        raise ValueError("No readable text found in this PDF.")

    return documents