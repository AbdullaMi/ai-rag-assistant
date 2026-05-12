import os

from pinecone import Pinecone
from dotenv import load_dotenv

load_dotenv()

pc = Pinecone(
    api_key=os.getenv("PINECONE_API_KEY")
)

index = pc.Index(
    os.getenv("PINECONE_INDEX_NAME")
)

import uuid

def store_embeddings(chunks, embeddings):

    vectors = []

    for i, embedding in enumerate(embeddings):

        vectors.append({
            "id": str(uuid.uuid4()),
            "values": embedding.tolist(),
            "metadata": {
                "text": chunks[i]
            }
        })

    index.upsert(vectors=vectors)


def search_similar(query_embedding):

    response = index.query(
        vector=query_embedding.tolist(),
        top_k=3,
        include_metadata=True
    )

    return response