def chunk_text(pages_data, chunk_size=500, overlap=100):
    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid chunk_size or overlap")
    chunks = []
    for entry in pages_data:
        text = entry["text"]
        start = 0
        chunk_index = 0
        while start < len(text):
            # Extract current chunk
            # Create chunk_data
            # Append to chunks
            current_chunk = text[start:start + chunk_size]
            
            chunk_data ={
                "page_number": entry["page_number"],
                "chunk_index": chunk_index,
                "text": current_chunk
            }
            chunks.append(chunk_data)
            start += chunk_size - overlap
            chunk_index += 1
    return chunks