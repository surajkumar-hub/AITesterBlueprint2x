import os
import json
import hashlib
import pandas as pd
import requests
from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import chromadb
from chromadb.utils.embedding_functions import OllamaEmbeddingFunction
from sentence_transformers import CrossEncoder

# --- Configuration ---------------------------------------------
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = "llama-3-70b-8192" # High performance model for advanced RAG
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "Data")
CHROMA_DB_DIR = os.path.join(BASE_DIR, "chroma_db")
COLLECTION_NAME = "advanced_test_cases"

# Advanced Chunking Config
CHUNK_SIZE = 1000       # tokens/chars
CHUNK_OVERLAP = 200     # overlap

app = Flask(__name__, static_folder="static", template_folder="templates")
CORS(app)

# --- Models Initialization -------------------------------------

# Stage 1: Dense Retrieval (Ollama/Nomic)
nomic_ef = OllamaEmbeddingFunction(
    model_name="nomic-embed-text",
    url="http://localhost:11434/api/embeddings"
)

# Stage 2: Re-ranking (Cross-Encoder)
# Note: This might take a moment to download on first run
reranker = CrossEncoder('BAAI/bge-reranker-v2-m3', max_length=512)

# Vector DB
chroma_client = chromadb.PersistentClient(path=CHROMA_DB_DIR)

def get_collection():
    return chroma_client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=nomic_ef,
        metadata={"hnsw:space": "cosine"}
    )

# --- Helper Functions -------------------------------------------

def process_file(file_path):
    """Read CSV or Excel and return a list of test cases."""
    if file_path.endswith('.csv'):
        df = pd.read_csv(file_path)
    elif file_path.endswith(('.xls', '.xlsx')):
        df = pd.read_excel(file_path)
    else:
        raise ValueError("Unsupported file format. Please upload CSV or Excel.")
    
    # Flatten rows into text blocks
    test_cases = []
    for idx, row in df.iterrows():
        # Convert row to a descriptive string
        content = " | ".join([f"{col}: {val}" for col, val in row.items() if pd.notna(val)])
        test_cases.append({
            "id": f"row_{idx}",
            "text": content,
            "metadata": row.to_dict()
        })
    return test_cases

def chunk_text(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    """Overlapping chunking logic."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append({
            "text": chunk,
            "start": start,
            "end": min(end, len(text))
        })
        if end >= len(text):
            break
        start = end - overlap
    return chunks

# --- API Routes --------------------------------------------------

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/upload", methods=["POST"])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
    
    file_path = os.path.join(DATA_DIR, file.filename)
    file.save(file_path)
    
    try:
        raw_test_cases = process_file(file_path)
        
        # Clear existing collection for a fresh start (Advanced RAG Explorer behavior)
        try:
            chroma_client.delete_collection(COLLECTION_NAME)
        except:
            pass
        collection = get_collection()
        
        ingested_data = []
        all_chunks_metadata = []
        
        for tc in raw_test_cases:
            chunks = chunk_text(tc["text"])
            for i, chunk in enumerate(chunks):
                chunk_id = f"{tc['id']}_chunk_{i}"
                
                metadata = tc["metadata"].copy()
                metadata["chunk_index"] = i
                metadata["original_id"] = tc["id"]
                metadata["source_file"] = file.filename
                
                # Sanitize metadata for Chroma (No nested dicts, only primitives)
                sanitized_meta = {k: str(v) for k, v in metadata.items() if not isinstance(v, (dict, list))}
                
                collection.add(
                    ids=[chunk_id],
                    documents=[chunk["text"]],
                    metadatas=[sanitized_meta]
                )
                
                all_chunks_metadata.append({
                    "id": chunk_id,
                    "text": chunk["text"],
                    "metadata": sanitized_meta,
                    "overlap": CHUNK_OVERLAP
                })
        
        return jsonify({
            "status": "success",
            "filename": file.filename,
            "total_rows": len(raw_test_cases),
            "total_chunks": len(all_chunks_metadata),
            "preview": all_chunks_metadata[:10] # Show first 10 chunks as preview
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/query", methods=["POST"])
def query_rag():
    data = request.json
    query = data.get("query", "")
    top_k = data.get("top_k", 20) # Retrieve more for re-ranking
    rerank_n = data.get("rerank_n", 5) # Final count for LLM
    
    if not query:
        return jsonify({"error": "No query provided"}), 400
    
    try:
        collection = get_collection()
        
        # --- STAGE 1: Retrieval ---
        results = collection.query(
            query_texts=[query],
            n_results=top_k,
            include=["documents", "metadatas", "distances"]
        )
        
        initial_chunks = []
        for i in range(len(results["ids"][0])):
            initial_chunks.append({
                "id": results["ids"][0][i],
                "text": results["documents"][0][i],
                "metadata": results["metadatas"][0][i],
                "score": 1 - results["distances"][0][i]
            })
            
        # --- STAGE 2: Re-ranking ---
        # Format pairs for Cross-Encoder: [[query, doc1], [query, doc2], ...]
        pairs = [[query, c["text"]] for c in initial_chunks]
        rerank_scores = reranker.predict(pairs)
        
        # Attach scores and sort
        for i, score in enumerate(rerank_scores):
            initial_chunks[i]["rerank_score"] = float(score)
            
        reranked_chunks = sorted(initial_chunks, key=lambda x: x["rerank_score"], reverse=True)
        final_context_chunks = reranked_chunks[:rerank_n]
        
        # --- STAGE 3: Generation ---
        context_text = "\n\n".join([f"Source {i+1}:\n{c['text']}" for i, c in enumerate(final_context_chunks)])
        
        prompt = f"""You are an Advanced AI Test Engineer for app.vwo.com.
Using the following retrieved context from our test case database, answer the user's request.

CONTEXT:
{context_text}

USER REQUEST:
{query}

Your response should be professional, structured, and reference the provided context where possible."""

        headers = {"Authorization": f"Bearer {GROQ_API_KEY}"}
        payload = {
            "model": GROQ_MODEL,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.5
        }
        
        response = requests.post(GROQ_API_URL, headers=headers, json=payload)
        response_json = response.json()
        
        answer = response_json["choices"][0]["message"]["content"]
        
        return jsonify({
            "answer": answer,
            "initial_retrieval_count": len(initial_chunks),
            "reranked_count": len(final_context_chunks),
            "retrieval_pipeline": initial_chunks, # All fetched chunks
            "reranked_pipeline": final_context_chunks # Only top N after rerank
        })
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5001)
