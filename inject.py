# inject.py

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

def ingest_to_chroma(chunks, metadatas, persist_dir="chroma_db"):
    try:
        vectordb = Chroma.from_texts(
            texts=chunks,
            embedding=embedding_model,
            metadatas=metadatas,
            persist_directory=persist_dir
        )

        vectordb.persist()
        print("Data successfully ingested into Chroma DB.")
        return vectordb
    
    except Exception as e:
        print(f"[ERROR] ingest_to_chroma: {e}")
        return None


def search_query(vectordb, query, k=5):
    try:
        if vectordb is None:
            print("[ERROR] Vectordb is None. Cannot run search.")
            return

        results = vectordb.similarity_search(query, k=k)

        for idx, r in enumerate(results):
            print(f"\n--- Result {idx + 1} ---")
            print("Text:", r.page_content)
            print("Metadata:", r.metadata)

    except Exception as e:
        print(f"[ERROR] search_query: {e}")
