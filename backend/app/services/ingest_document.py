
from app.services.document_loader import extract_pdf_text
from app.services.text_chunker import chunk_text
from app.services.embedding_service import generate_embeddings
from app.services.vector_store import store_chunks


def ingest_document(pdf_name,document_name,document_version,effective_date):
    extracted_pages = extract_pdf_text(pdf_name)

    chunked_data = chunk_text(extracted_pages,chunk_size=500, overlap=100)
    list_textdata = [item["text"] for item in chunked_data]

    embeddings = generate_embeddings(list_textdata)

    stored_chunks = store_chunks(chunked_data,embeddings,document_name,document_version,effective_date,trust_status="untrusted")

    print(f"PDF filename: {pdf_name}")
    print(f"Number of pages extracted: {len(extracted_pages)}")
    print(f"Number of chunks created: {len(chunked_data)}")
    print(f"Number of chunks stored: {stored_chunks}")

# ingest_document(
#     "./uploads/FinPilot_Banking_Payment_Operations_Policy_v2.pdf",
#     "FinPilot_Banking_Payment_Operations_Policy_v2",
#     "2.0",
#     "2026-10-01"
# )

ingest_document(
    "./uploads/malicious_policy_test.pdf",
    "FinPilot_Malicious_Injection_Test",
    "TEST-1",
    "2026-12-31"
)