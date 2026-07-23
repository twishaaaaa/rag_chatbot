import chromadb
from sentence_transformers import SentenceTransformer

client = chromadb.PersistentClient(path="./db")
model = SentenceTransformer("all-MiniLM-L6-v2")

def get_collection(file_id):
    # one collection per uploaded file, fully isolated
    return client.get_or_create_collection(name=f"doc_{file_id}")

def store_chunks(chunks, file_id):
    collection = get_collection(file_id)
    embeddings = model.encode(chunks)
    ids = [f"{file_id}_{i}" for i in range(len(chunks))]
    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings.tolist()
    )

def search(question, file_id):
    collection = get_collection(file_id)
    question_embedding = model.encode(question).tolist()
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=3
    )
    return results
