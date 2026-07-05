import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

knowledge_folder = "knowledge_base"

documents = []

for file in os.listdir(knowledge_folder):

    if file.endswith(".txt"):

        with open(os.path.join(knowledge_folder, file),
                  "r",
                  encoding="utf-8") as f:

            documents.append(f.read())


def chunk_text(text, chunk_size=250):

    chunks = []

    for i in range(0, len(text), chunk_size):

        chunks.append(text[i:i+chunk_size])

    return chunks


chunks = []

for doc in documents:
    chunks.extend(chunk_text(doc))

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = embedding_model.encode(chunks)

index = faiss.IndexFlatL2(embeddings.shape[1])

index.add(np.array(embeddings))


def retrieve_documents(query, top_k=3):

    query_embedding = embedding_model.encode([query])

    distances, indices = index.search(
        np.array(query_embedding),
        top_k
    )

    return [chunks[idx] for idx in indices[0]]