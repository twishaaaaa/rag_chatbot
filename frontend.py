import streamlit as st
import requests

st.set_page_config(page_title="RAG Chatbot", page_icon="🤖")
st.title("📄 RAG PDF Chatbot")

uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file:
    file_id = f"{uploaded_file.name}_{uploaded_file.size}"
    if st.session_state.get("uploaded_file_id") != file_id:
        with st.spinner("Processing PDF..."):
            files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
            response = requests.post("http://127.0.0.1:8000/upload", files=files)
            if response.status_code == 200:
                st.session_state["uploaded_file_id"] = response.json()["file_id"]
                st.success("PDF uploaded successfully!")

question = st.text_input("Ask a question")

if st.button("Ask"):
    if "uploaded_file_id" not in st.session_state:
        st.warning("Please upload a PDF first.")
    else:
        response = requests.get(
            "http://127.0.0.1:8000/ask",
            params={"question": question, "file_id": st.session_state["uploaded_file_id"]}
        )
        if response.status_code == 200:
            answer = response.json()
            st.subheader("Answer")
            st.write(answer["answer"])
