import os
os.environ['HF_HUB_OFFLINE'] = '1'

from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    'sentence-transformers/all-MiniLM-L6-v2'
)

def generate_embeddings(chunks):

    embeddings = model.encode(chunks)

    return embeddings