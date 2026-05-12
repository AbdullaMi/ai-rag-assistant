import os
import shutil

from fastapi import FastAPI, UploadFile, File, Query
from fastapi.middleware.cors import CORSMiddleware

from services.pdf_service import extract_text
from services.chunk_service import create_chunks
from services.embedding_service import (
    generate_embeddings,
    model
)
from services.vector_service import (
    store_embeddings,
    search_similar
)
from services.llm_service import ask_llm

app = FastAPI()

# CORS

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Upload API

@app.post("/upload")

async def upload_pdf(file: UploadFile = File(...)):

    os.makedirs("uploads", exist_ok=True)

    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract text

    text = extract_text(file_path)

    # Chunking

    chunks = create_chunks(text)

    # Embeddings

    embeddings = generate_embeddings(chunks)

    # Store in Pinecone

    store_embeddings(chunks, embeddings)

    return {
        "message": "PDF uploaded successfully",
        "chunks": len(chunks)
    }


# Chat API

@app.post("/chat")

async def chat(question: str = Query(...)):

    # Create embedding for question

    query_embedding = model.encode(question)

    # Search similar chunks

    results = search_similar(query_embedding)

    context = ""

    for match in results["matches"]:

        context += match["metadata"]["text"]

        context += "\n\n"

    # Ask LLM

    answer = ask_llm(context, question)

    return {
        "question": question,
        "answer": answer
    }