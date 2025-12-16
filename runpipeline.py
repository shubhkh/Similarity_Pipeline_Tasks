# runpipeline.py

from extract import extract_text
from chunk import chunk_text
from inject import ingest_to_chroma, search_query

def run_pipeline(pdf_path, query):
    try:
        file_name = pdf_path.split("/")[-1]
        
        print("\nStep 1: Extracting text...")
        full_text = extract_text(pdf_path)

        print("Step 2: Chunking text...")
        chunks, metadata = chunk_text(full_text, file_name)

        print("Step 3: Ingesting into Chroma DB...")
        vectordb = ingest_to_chroma(chunks, metadata)

        print("Step 4: Running similarity search...")
        search_query(vectordb, query, k=5)

    except Exception as e:
        print(f"[ERROR] run_pipeline: {e}")


# Run the pipeline
run_pipeline("SQL Interview Questions and Answers.pdf", "Explain SQL")
