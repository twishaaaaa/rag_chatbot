from fastapi import FastAPI, UploadFile
import os
from pdf_loader import (extract_text, chunk_text)
from vector_store import (store_chunks, search)
from rag import (generate_answer)

app = FastAPI()


import time

@app.post("/upload")
async def upload_pdf(file: UploadFile):

    start = time.time()

    os.makedirs("uploads", exist_ok=True)

    path = f"uploads/{file.filename}"

    with open(path, "wb") as f:
        f.write(await file.read())

    print("Saving:", time.time() - start)

    t = time.time()
    text = extract_text(path)
    print("Extract:", time.time() - t)

    t = time.time()
    chunks = chunk_text(text)
    print("Chunk:", time.time() - t)

    t = time.time()
    store_chunks(chunks)
    print("Store:", time.time() - t)

    print("Total:", time.time() - start)

    return {"message": "Done"}

@app.get("/ask")
def ask(question: str):

    # Search relevant chunks
    results = search(question)

    context = "\n".join(
        results["documents"][0]
    )

    # Generate answer
    answer = generate_answer(
        question,
        context
    )

    return {
        "question": question,
        "answer": answer
    }