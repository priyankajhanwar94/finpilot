import pymupdf

def extract_pdf_text(pdf_path: str) -> list[dict]:
    with pymupdf.open(pdf_path) as document:
        pages_data = []
        for i, page in enumerate(document):
            page_num = i + 1
            text = page.get_text()
            if not text.strip():
                continue  # Skip empty pages
            page_data = {
                "page_number": page_num,
                "text": text
            }
            pages_data.append(page_data)
        return pages_data