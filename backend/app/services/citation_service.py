# from app.services.search_dense import search_dense

def format_citation(result):
    metadata = result["metadata"]
    return {
        "document_name": metadata.get("document_name"),
        "document_version": metadata.get("document_version"),
        "effective_date": metadata.get("effective_date"),
        "page_number": metadata.get("page_number"),
        "chunk_id": result["id"]
    }

def build_evidence(results):
    output =[]
    for result in results:
        data = {
            "evidence" : result["document"],
            "citation" : format_citation(result)
        }
        output.append(data)
    return output