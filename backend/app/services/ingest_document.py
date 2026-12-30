
from app.services.document_loader import extract_pdf_text
from app.services.text_chunker import chunk_text
from app.services.embedding_service import generate_embeddings
from app.services.vector_store import store_chunks


def ingest_document(pdf_name):
    extracted_pages = extract_pdf_text(pdf_name)
    chunked_data = chunk_text(extracted_pages,chunk_size=500, overlap=100)
    list_textdata = []
    list_textdata = [item["text"] for item in chunked_data]
    embeddings = generate_embeddings(list_textdata)
    document_version = "2.0"
    effective_date = "2026-10-01"
    stored_chunks = store_chunks(chunked_data,embeddings,"FinPilot_Banking_Payment_Operations_Policy_v2",document_version,effective_date)
    print(f"PDF filename: {pdf_name}")
    print(f"Number of pages extracted: {len(extracted_pages)}")
    print(f"Number of chunks created: {len(chunked_data)}")
    print(f"Number of chunks stored: {stored_chunks}")

ingest_document("./uploads/FinPilot_Banking_Payment_Operations_Policy_v2.pdf")