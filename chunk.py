# chunk.py

from langchain.text_splitter import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)

def chunk_text(full_text, file_name):
    try:
        chunks = splitter.split_text(full_text)
        unique_chunks = list(dict.fromkeys(chunks))

        metadata = [
            {"file_name": file_name, "chunk_id": i}
            for i in range(len(unique_chunks))
        ]

        return unique_chunks, metadata
    
    except Exception as e:
        print(f"[ERROR] chunk_text: {e}")
        return [], []
