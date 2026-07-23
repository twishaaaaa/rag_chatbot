from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv(
        "GROQ_API_KEY"
    )
)


def generate_answer(
    question,
    context
):

    prompt = f"""
Context:
{context}

Question:
{question}

Answer the question using only the information in the context above.
If the context does not contain enough information to answer, respond exactly with:
"I don't have enough information in the document to answer that."
"""

    response = (
        client.chat.completions.create(
            model=
            "llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )
    )

    return (
        response
        .choices[0]
        .message
        .content
    )
