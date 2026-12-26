
import pymupdf
from pathlib import Path


def load_pdfs(data_folder: str):
    documents = []

    folder = Path(data_folder)

    if not folder.exists():
        raise FileNotFoundError(f"PDF folder not found: {folder}")

    pdf_files = sorted(folder.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError("No PDF files found!")

    for pdf_file in pdf_files:

        if pdf_file.stat().st_size == 0:
            raise ValueError(
                f"{pdf_file.name} is empty. "
                "Please replace it with the original PDF."
            )

        pdf = pymupdf.open(pdf_file)

        for page_number, page in enumerate(pdf, start=1):
            text = page.get_text("text").strip()

            if text:
                documents.append({
                    "text": text,
                    "source": pdf_file.name,
                    "page": page_number
                })

        pdf.close()

    return documents
