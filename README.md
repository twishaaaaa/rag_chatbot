# RAG PDF Chatbot

Upload a PDF and ask questions about it. The app extracts text from the PDF, stores it as embeddings in ChromaDB, and uses a Groq LLM to answer questions based on the relevant content.

## Tech Stack
- **Backend:** FastAPI
- **Frontend:** Streamlit
- **Vector DB:** ChromaDB
- **Embeddings:** Sentence Transformers (`all-MiniLM-L6-v2`)
- **LLM:** Groq (`llama-3.3-70b-versatile`)


## 📷 Screenshots

### uploading 

![uploading](assets/uploading.png)

### uploading 

![uploaded](assets/uploaded.png)

### ask 

![ask](assets/ask.png)
---
## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Create a `.env` file in the project root:
   ```
   GROQ_API_KEY=your_groq_api_key
   ```
3. Start the backend:
   ```bash
   uvicorn main:app --reload
   ```
4. Start the frontend (in a new terminal):
   ```bash
   streamlit run frontend.py
   ```
5. Open the Streamlit link, upload a PDF, and ask your question.

## How it works
1. PDF is uploaded and text is extracted.
2. Text is split into chunks and embedded.
3. Embeddings are stored in ChromaDB.
4. On a question, relevant chunks are retrieved and sent to the LLM as context.
5. The LLM's answer is returned to the user.

## Note
This is a basic prototype — it currently works best with one PDF at a time. Uploading multiple PDFs isn't isolated yet (all chunks go into one shared collection).
