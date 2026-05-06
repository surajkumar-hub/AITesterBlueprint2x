"""
Basic RAG System - Flask Backend
================================
PDF Ingestion -> Nomic Embed (Ollama) -> ChromaDB -> Groq LLM
"""

import os
import json
import re
import hashlib
import requests
from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import chromadb
from chromadb.utils.embedding_functions import OllamaEmbeddingFunction
from PyPDF2 import PdfReader

# --- Configuration ---------------------------------------------
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = "llama-3.2-1b-preview"  # ~1.2B parameter open model
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Data")
CHROMA_DB_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chroma_db")
COLLECTION_NAME = "vwo_prd_documents"

CHUNK_SIZE = 500       # characters per chunk
CHUNK_OVERLAP = 100    # overlap between chunks

# --- Flask App --------------------------------------------------
app = Flask(__name__)
CORS(app)

# --- Initialize Nomic Embedding via Ollama ----------------------
nomic_ef = OllamaEmbeddingFunction(
    model_name="nomic-embed-text",
    url="http://localhost:11434/api/embeddings"
)

# --- Initialize ChromaDB ----------------------------------------
chroma_client = chromadb.PersistentClient(path=CHROMA_DB_DIR)


def get_collection():
    """Get or create the ChromaDB collection."""
    return chroma_client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=nomic_ef,
        metadata={"hnsw:space": "cosine"}
    )


# --- PDF Processing ---------------------------------------------
def extract_text_from_pdf(pdf_path):
    """Extract text from a PDF file page by page."""
    reader = PdfReader(pdf_path)
    pages = []
    for i, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        text = re.sub(r'\s+', ' ', text).strip()
        if text:
            pages.append({
                "page_number": i + 1,
                "text": text
            })
    return pages


def chunk_text(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    """Split text into overlapping chunks."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        
        # Try to break at a sentence boundary
        if end < len(text):
            last_period = chunk.rfind('.')
            last_newline = chunk.rfind('\n')
            break_point = max(last_period, last_newline)
            if break_point > chunk_size * 0.3:
                chunk = text[start:start + break_point + 1]
                end = start + break_point + 1

        chunks.append(chunk.strip())
        start = end - overlap
    
    return chunks


def ingest_pdfs():
    """Ingest all PDFs from the Data directory into ChromaDB."""
    collection = get_collection()
    
    # Check if already ingested
    existing = collection.count()
    if existing > 0:
        print(f"Collection already has {existing} documents. Clearing for re-ingestion...")
        chroma_client.delete_collection(COLLECTION_NAME)
        collection = chroma_client.create_collection(
            name=COLLECTION_NAME,
            embedding_function=nomic_ef,
            metadata={"hnsw:space": "cosine"}
        )

    all_chunks = []
    pdf_files = [f for f in os.listdir(DATA_DIR) if f.lower().endswith('.pdf')]
    
    if not pdf_files:
        print("No PDF files found in Data directory!")
        return []

    for pdf_file in pdf_files:
        pdf_path = os.path.join(DATA_DIR, pdf_file)
        print(f"\n[Processing] {pdf_file}")
        
        pages = extract_text_from_pdf(pdf_path)
        print(f"   Extracted {len(pages)} pages")
        
        for page_data in pages:
            chunks = chunk_text(page_data["text"])
            for j, chunk in enumerate(chunks):
                chunk_id = hashlib.md5(
                    f"{pdf_file}_{page_data['page_number']}_{j}".encode()
                ).hexdigest()
                
                all_chunks.append({
                    "id": chunk_id,
                    "document": chunk,
                    "metadata": {
                        "source": pdf_file,
                        "page": page_data["page_number"],
                        "chunk_index": j,
                        "char_count": len(chunk)
                    }
                })

    # Add to ChromaDB in batches
    batch_size = 50
    for i in range(0, len(all_chunks), batch_size):
        batch = all_chunks[i:i + batch_size]
        collection.add(
            ids=[c["id"] for c in batch],
            documents=[c["document"] for c in batch],
            metadatas=[c["metadata"] for c in batch]
        )
        print(f"   Added batch {i // batch_size + 1} ({len(batch)} chunks)")

    print(f"\n[Success] Total chunks ingested: {len(all_chunks)}")
    return all_chunks


# --- Query Functions ---------------------------------------------
def query_chromadb(query_text, n_results=5):
    """Query ChromaDB and return relevant chunks with distances."""
    collection = get_collection()
    results = collection.query(
        query_texts=[query_text],
        n_results=n_results,
        include=["documents", "metadatas", "distances"]
    )
    
    retrieved = []
    if results and results["documents"]:
        for i in range(len(results["documents"][0])):
            retrieved.append({
                "chunk_id": results["ids"][0][i],
                "text": results["documents"][0][i],
                "metadata": results["metadatas"][0][i],
                "distance": results["distances"][0][i],
                "relevance_score": round(1 - results["distances"][0][i], 4)
            })
    
    return retrieved


def query_groq(user_question, context_chunks):
    """Send question + context to Groq LLM."""
    context = "\n\n---\n\n".join([
        f"[Chunk from Page {c['metadata']['page']}, Relevance: {c['relevance_score']}]\n{c['text']}"
        for c in context_chunks
    ])
    
    system_prompt = """You are a helpful assistant that answers questions based ONLY on the provided context from a Product Requirements Document (PRD) for VWO Login Dashboard. 
    
Rules:
- Answer ONLY based on the provided context
- If the answer is not in the context, say "I cannot find this information in the PRD."
- Be concise and specific
- Reference the page numbers when possible"""

    user_prompt = f"""Context from the VWO PRD:
{context}

---

Question: {user_question}

Please answer based on the context above."""

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        "temperature": 0.3,
        "max_tokens": 1024
    }

    try:
        response = requests.post(GROQ_API_URL, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]
    except requests.exceptions.HTTPError as e:
        error_detail = ""
        try:
            error_detail = response.json().get("error", {}).get("message", str(e))
        except Exception:
            error_detail = str(e)
        return f"Groq API Error: {error_detail}"
    except Exception as e:
        return f"Error calling Groq: {str(e)}"


# --- API Routes --------------------------------------------------
@app.route("/")
def index():
    """Serve the main HTML page."""
    return render_template("index.html")


@app.route("/api/ingest", methods=["POST"])
def api_ingest():
    """Ingest PDFs into ChromaDB."""
    try:
        chunks = ingest_pdfs()
        return jsonify({
            "status": "success",
            "message": f"Ingested {len(chunks)} chunks",
            "chunk_count": len(chunks),
            "chunks": chunks[:5]  # Return first 5 as preview
        })
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route("/api/chunks", methods=["GET"])
def api_get_chunks():
    """Get all chunks from ChromaDB."""
    try:
        collection = get_collection()
        count = collection.count()
        
        if count == 0:
            return jsonify({"status": "empty", "chunks": [], "count": 0})
        
        # Get all documents
        results = collection.get(
            include=["documents", "metadatas"]
        )
        
        chunks = []
        for i in range(len(results["ids"])):
            chunks.append({
                "id": results["ids"][i],
                "text": results["documents"][i],
                "metadata": results["metadatas"][i]
            })
        
        # Sort by page and chunk_index
        chunks.sort(key=lambda x: (x["metadata"].get("page", 0), x["metadata"].get("chunk_index", 0)))
        
        return jsonify({
            "status": "success",
            "count": count,
            "chunks": chunks
        })
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route("/api/query", methods=["POST"])
def api_query():
    """Query the RAG system."""
    data = request.json
    question = data.get("question", "")
    n_results = data.get("n_results", 5)
    
    if not question:
        return jsonify({"status": "error", "message": "No question provided"}), 400
    
    try:
        # Step 1: Retrieve relevant chunks from ChromaDB
        retrieved_chunks = query_chromadb(question, n_results)
        
        if not retrieved_chunks:
            return jsonify({
                "status": "success",
                "answer": "No relevant documents found. Please ingest PDFs first.",
                "retrieved_chunks": [],
                "pipeline": {
                    "query": question,
                    "embedding_model": "nomic-embed-text",
                    "vector_db": "ChromaDB",
                    "llm": GROQ_MODEL,
                    "chunks_retrieved": 0
                }
            })
        
        # Step 2: Send to Groq for answer generation
        answer = query_groq(question, retrieved_chunks)
        
        return jsonify({
            "status": "success",
            "answer": answer,
            "retrieved_chunks": retrieved_chunks,
            "pipeline": {
                "query": question,
                "embedding_model": "nomic-embed-text",
                "vector_db": "ChromaDB",
                "llm": GROQ_MODEL,
                "chunks_retrieved": len(retrieved_chunks),
                "total_chunks_in_db": get_collection().count()
            }
        })
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route("/api/database", methods=["GET"])
def api_database():
    """Get database statistics and metadata."""
    try:
        collection = get_collection()
        count = collection.count()
        
        # Get sample data
        if count > 0:
            sample = collection.peek(limit=10)
            pdf_files = set()
            pages = set()
            
            all_data = collection.get(include=["metadatas"])
            for meta in all_data["metadatas"]:
                pdf_files.add(meta.get("source", "unknown"))
                pages.add(meta.get("page", 0))
            
            return jsonify({
                "status": "success",
                "collection_name": COLLECTION_NAME,
                "total_chunks": count,
                "pdf_files": list(pdf_files),
                "total_pages": len(pages),
                "embedding_model": "nomic-embed-text",
                "embedding_dimensions": 768,
                "distance_metric": "cosine",
                "storage_path": CHROMA_DB_DIR,
                "sample_ids": sample["ids"][:5]
            })
        else:
            return jsonify({
                "status": "empty",
                "collection_name": COLLECTION_NAME,
                "total_chunks": 0,
                "message": "Database is empty. Please ingest PDFs first."
            })
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route("/api/pdf-text", methods=["GET"])
def api_pdf_text():
    """Get the raw text extracted from PDFs."""
    try:
        pdf_files = [f for f in os.listdir(DATA_DIR) if f.lower().endswith('.pdf')]
        all_pages = []
        
        for pdf_file in pdf_files:
            pdf_path = os.path.join(DATA_DIR, pdf_file)
            pages = extract_text_from_pdf(pdf_path)
            for page in pages:
                page["source"] = pdf_file
            all_pages.extend(pages)
        
        return jsonify({
            "status": "success",
            "pages": all_pages,
            "total_pages": len(all_pages)
        })
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


# --- Main --------------------------------------------------------
if __name__ == "__main__":
    print("=" * 60)
    print("[SYSTEM] Basic RAG System - VWO PRD")
    print("=" * 60)
    print(f"[DATA]   Data Directory: {DATA_DIR}")
    print(f"[DB]     ChromaDB Path:  {CHROMA_DB_DIR}")
    print(f"[EMBED]  Embedding:      nomic-embed-text (Ollama)")
    print(f"[LLM]    LLM:            {GROQ_MODEL} (Groq)")
    print("=" * 60)
    
    # Auto-ingest on startup if DB is empty
    collection = get_collection()
    if collection.count() == 0:
        print("\n[INFO] No data found. Auto-ingesting PDFs...")
        ingest_pdfs()
    else:
        print(f"\n[OK] Database ready with {collection.count()} chunks")
    
    print("\n[SERVER] Starting server at http://localhost:5000")
    app.run(debug=True, port=5000)
