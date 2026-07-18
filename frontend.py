import streamlit as st
import requests

st.set_page_config(
    page_title="RAG Chatbot",
    page_icon="🤖"
)
#title
st.title("📄 RAG PDF Chatbot")

# Upload PDF
uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file:

    # Create a unique ID for the selected PDF
    file_id = f"{uploaded_file.name}_{uploaded_file.size}"

    # Upload only once for this selected PDF
    if st.session_state.get("uploaded_file_id") != file_id:

        with st.spinner("Processing PDF..."):

            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file.getvalue(),
                    "application/pdf"
                )
            }

            response = requests.post(
                "http://127.0.0.1:8000/upload",
                files=files
            )

            if response.status_code == 200:
                st.session_state["uploaded_file_id"] = file_id
                st.success("PDF uploaded successfully!")

# Ask Question
question = st.text_input(
    "Ask a question"
)

if st.button("Ask"):

    response = requests.get(
        "http://127.0.0.1:8000/ask",
        params={
            "question": question
        }
    )

    if response.status_code == 200:

        answer = response.json()

        st.subheader("Answer")

        st.write(
            answer["answer"]
        )