from fastapi import FastAPI, UploadFile
import os
from pdf_loader import extract_text, chunk_text
from vector_store import store_chunks, search
from rag import generate_answer

app = FastAPI()

@app.post("/upload")
async def upload_pdf(file: UploadFile):
    os.makedirs("uploads", exist_ok=True)
    path = f"uploads/{file.filename}"
    with open(path, "wb") as f:
        f.write(await file.read())

    file_id = file.filename.replace(" ", "_").replace(".", "_")

    text = extract_text(path)
    chunks = chunk_text(text)
    store_chunks(chunks, file_id)

    return {"message": "Done", "file_id": file_id}

@app.get("/ask")
def ask(question: str, file_id: str):
    results = search(question, file_id)
    context = "\n".join(results["documents"][0])
    answer = generate_answer(question, context)
    return {"question": question, "answer": answer}
