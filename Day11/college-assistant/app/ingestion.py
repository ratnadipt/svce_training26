from pathlib import Path

from pypdf import PdfReader
from langchain_core.documents import Document


def load_documents(data_dir="data"):

    documents = []

    data_path = Path(data_dir)

    if not data_path.exists():
        raise FileNotFoundError(
            f"Data folder not found: {data_path}"
        )

    # Load TXT files
    for file_path in data_path.glob("*.txt"):

        text = file_path.read_text(encoding="utf-8")

        if text.strip():

            doc = Document(
                page_content=text,
                metadata={
                    "source": file_path.name,
                    "file_type": "txt"
                }
            )

            documents.append(doc)

    # Load PDF files
    for file_path in data_path.glob("*.pdf"):

        reader = PdfReader(str(file_path))

        for page_number, page in enumerate(reader.pages, start=1):

            text = page.extract_text() or ""

            if text.strip():

                doc = Document(
                    page_content=text,
                    metadata={
                        "source": file_path.name,
                        "page": page_number,
                        "file_type": "pdf"
                    }
                )

                documents.append(doc)

    return documents