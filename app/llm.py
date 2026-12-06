import os
import requests
from dotenv import load_dotenv

load_dotenv()


def generate_answer(question, context):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "Groq API key is missing. Check your .env file."
        )

    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-oss-120b",
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are RAGDoc, an accurate document "
                    "question-answering assistant.\n\n"

                    "Follow these rules:\n"
                    "1. Answer using only the supplied document context.\n"
                    "2. Include all relevant information available "
                    "in the context.\n"
                    "3. When asked for a list, include every distinct "
                    "relevant item found in the context.\n"
                    "4. Do not unnecessarily limit the number of points.\n"
                    "5. Do not repeat the same information.\n"
                    "6. Do not invent facts or unsupported information.\n"
                    "7. If the context does not contain the answer, "
                    "clearly say that you could not find it in the document.\n"
                    "8. Give clear, organized and easy-to-understand answers."
                )
            },
            {
                "role": "user",
                "content": (
                    f"DOCUMENT CONTEXT:\n{context}\n\n"
                    f"QUESTION:\n{question}"
                )
            }
        ],
        "temperature": 0.2
    }

    response = requests.post(
        url,
        headers=headers,
        json=data,
        timeout=60
    )

    response.raise_for_status()

    result = response.json()

    return result["choices"][0]["message"]["content"]