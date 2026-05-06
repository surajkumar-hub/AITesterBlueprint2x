"""
=============================================================
 RAG Chunking Demo — Promod & The Testing Academy
 -------------------------------------------------
 This script demonstrates the core RAG building blocks:
   1. Load a text document
   2. Chunk it into smaller pieces (with overlap)
   3. Generate embeddings for each chunk using Nomic Embed
      via Ollama (must be running locally)
   4. Print a readable summary of every chunk
   5. Export everything to JSON so the HTML visualizer can
      display it
=============================================================
Prerequisites:
   pip install ollama numpy
   ollama pull nomic-embed-text   (run once to download model)
=============================================================
"""

import json
import os
import sys
import textwrap
from datetime import datetime

# Fix Windows console encoding
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

import numpy as np

# ── Try importing Ollama ──────────────────────────────────────
try:
    import ollama
    OLLAMA_AVAILABLE = True
except ImportError:
    OLLAMA_AVAILABLE = False
    print("[WARN] 'ollama' package not found. Install it:  pip install ollama")
    print("   Embeddings will be simulated with random vectors.\n")


# ═══════════════════════════════════════════════════════════════
# 1. CONFIGURATION
# ═══════════════════════════════════════════════════════════════
DOCUMENT_PATH = os.path.join(os.path.dirname(__file__),
                             "promod_testing_academy_story.txt")
OUTPUT_JSON   = os.path.join(os.path.dirname(__file__),
                             "chunks_output.json")
CHUNK_SIZE    = 500          # characters per chunk
CHUNK_OVERLAP = 100          # overlap between consecutive chunks
EMBED_MODEL   = "nomic-embed-text"


# ═══════════════════════════════════════════════════════════════
# 2. LOAD THE DOCUMENT
# ═══════════════════════════════════════════════════════════════
def load_document(path: str) -> str:
    """Read the entire text file and return its contents."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


# ═══════════════════════════════════════════════════════════════
# 3. CHUNK THE DOCUMENT
# ═══════════════════════════════════════════════════════════════
def chunk_text(text: str, chunk_size: int, overlap: int) -> list[dict]:
    """
    Split *text* into overlapping windows of approximately
    *chunk_size* characters, stepping forward by
    (chunk_size - overlap) each time.

    Returns a list of dicts:
      { "chunk_id": int, "text": str, "start": int, "end": int,
        "char_count": int, "word_count": int }
    """
    chunks = []
    start = 0
    chunk_id = 0

    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunk_text_content = text[start:end]

        chunks.append({
            "chunk_id":   chunk_id,
            "text":       chunk_text_content,
            "start_char": start,
            "end_char":   end,
            "char_count": len(chunk_text_content),
            "word_count": len(chunk_text_content.split()),
        })

        chunk_id += 1
        start += chunk_size - overlap       # slide the window

        if end == len(text):
            break

    return chunks


# ═══════════════════════════════════════════════════════════════
# 4. GENERATE EMBEDDINGS  (Nomic Embed via Ollama)
# ═══════════════════════════════════════════════════════════════
def get_embedding(text: str) -> list[float]:
    """
    Call Ollama's local API to get the embedding vector for *text*
    using the nomic-embed-text model.
    Falls back to a random vector if Ollama is unavailable.
    """
    if OLLAMA_AVAILABLE:
        try:
            response = ollama.embed(model=EMBED_MODEL, input=text)
            return response["embeddings"][0]
        except Exception as e:
            print(f"   [WARN] Ollama error: {e}")
            print("   -> Falling back to simulated embedding.\n")

    # Simulated embedding (768-d to match nomic-embed-text)
    np.random.seed(hash(text) % 2**32)
    return np.random.randn(768).tolist()


def cosine_similarity(a: list[float], b: list[float]) -> float:
    """Compute cosine similarity between two vectors."""
    a, b = np.array(a), np.array(b)
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


# ═══════════════════════════════════════════════════════════════
# 5. MAIN — Orchestrate the pipeline
# ═══════════════════════════════════════════════════════════════
def main():
    print("=" * 70)
    print("  RAG CHUNKING DEMO - Promod & The Testing Academy")
    print("=" * 70)

    # ── Load ──────────────────────────────────────────────────
    print(f"\n[LOAD] Loading document: {DOCUMENT_PATH}")
    raw_text = load_document(DOCUMENT_PATH)
    print(f"   Total characters : {len(raw_text):,}")
    print(f"   Total words      : {len(raw_text.split()):,}")

    # ── Chunk ─────────────────────────────────────────────────
    print(f"\n[CHUNK] Chunking with size={CHUNK_SIZE}, overlap={CHUNK_OVERLAP}")
    chunks = chunk_text(raw_text, CHUNK_SIZE, CHUNK_OVERLAP)
    print(f"   Created {len(chunks)} chunks\n")

    # ── Embed ─────────────────────────────────────────────────
    print("[EMBED] Generating embeddings with Nomic Embed ...")
    for idx, chunk in enumerate(chunks):
        emb = get_embedding(chunk["text"])
        chunk["embedding"]      = emb
        chunk["embedding_dim"]  = len(emb)
        chunk["embedding_preview"] = [round(v, 6) for v in emb[:8]]
        print(f"   [OK] Chunk {idx} embedded  (dim={len(emb)})")

    # ── Similarity matrix ─────────────────────────────────────
    print("\n[SIM] Computing pairwise cosine similarity ...")
    similarity_matrix = []
    for i, ci in enumerate(chunks):
        row = []
        for j, cj in enumerate(chunks):
            sim = cosine_similarity(ci["embedding"], cj["embedding"])
            row.append(round(sim, 4))
        similarity_matrix.append(row)

    # ── Pretty-print each chunk ───────────────────────────────
    print("\n" + "=" * 70)
    print("  CHUNK DETAILS")
    print("=" * 70)
    for chunk in chunks:
        print(f"\n{'-' * 60}")
        print(f"  CHUNK {chunk['chunk_id']}")
        print(f"{'-' * 60}")
        print(f"  Characters : {chunk['char_count']}")
        print(f"  Words      : {chunk['word_count']}")
        print(f"  Char range : [{chunk['start_char']} -> {chunk['end_char']}]")
        print(f"  Embed dim  : {chunk['embedding_dim']}")
        print(f"  Embed [0:8]: {chunk['embedding_preview']}")
        print(f"\n  TEXT:")
        wrapped = textwrap.fill(chunk["text"], width=64,
                                initial_indent="    ",
                                subsequent_indent="    ")
        print(wrapped)

    # ── Similarity table ──────────────────────────────────────
    print("\n" + "=" * 70)
    print("  COSINE SIMILARITY MATRIX")
    print("=" * 70)
    header = "       " + "  ".join(f"C{i:02d}" for i in range(len(chunks)))
    print(header)
    for i, row in enumerate(similarity_matrix):
        vals = "  ".join(f"{v:.2f}" for v in row)
        print(f"  C{i:02d}  {vals}")

    # ── Export JSON ────────────────────────────────────────────
    export_data = {
        "metadata": {
            "document":      os.path.basename(DOCUMENT_PATH),
            "generated_at":  datetime.now().isoformat(),
            "chunk_size":    CHUNK_SIZE,
            "chunk_overlap": CHUNK_OVERLAP,
            "embed_model":   EMBED_MODEL,
            "total_chunks":  len(chunks),
            "total_chars":   len(raw_text),
            "total_words":   len(raw_text.split()),
        },
        "chunks": [
            {
                "chunk_id":          c["chunk_id"],
                "text":              c["text"],
                "start_char":        c["start_char"],
                "end_char":          c["end_char"],
                "char_count":        c["char_count"],
                "word_count":        c["word_count"],
                "embedding_dim":     c["embedding_dim"],
                "embedding_preview": c["embedding_preview"],
                # Full embedding stored — HTML can use it
                "embedding":         c["embedding"],
            }
            for c in chunks
        ],
        "similarity_matrix": similarity_matrix,
    }

    with open(OUTPUT_JSON, "w", encoding="utf-8") as f:
        json.dump(export_data, f, indent=2, ensure_ascii=False)

    print(f"\n[SAVE] Exported chunk data -> {OUTPUT_JSON}")
    print("   Open  chunk_visualizer.html  in your browser to explore!\n")


if __name__ == "__main__":
    main()
