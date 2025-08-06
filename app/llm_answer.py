#llm_answer.py
import requests

OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3"

def get_llm_answer(pdf_text, user_query):
    prompt = f"""
You are a helpful assistant. Answer the user's question based only on the following PDF content:
{pdf_text[:3000]}
Question: {user_query}
Only answer if you find relevant information and mention the page number.
Answer:
    """
    try:
        response = requests.post(
            OLLAMA_API_URL,
            json={"model": MODEL_NAME, "prompt": prompt, "stream": False}
        )
        response.raise_for_status()
        return response.json().get("response", "⚠️ No answer generated.")
    except Exception as e:
        return f"[ERROR] LLaMA3 request failed: {e}"
