import chromadb

from sentence_transformers import (SentenceTransformer)

client = chromadb.PersistentClient(
    path="./db"
)

collection = client.get_or_create_collection(
    name="documents"
)

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def store_chunks(chunks):

    embeddings = model.encode(chunks)

    ids = [str(i) for i in range(len(chunks))]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings.tolist()
)
            
        


def search(question):

    question_embedding = model.encode(question).tolist()

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=3
    )

    return results