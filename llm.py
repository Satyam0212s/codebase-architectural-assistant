import os
import requests


def generate_answer(provider: str, prompt: str) -> str:
    if provider != "Groq":
        raise ValueError("Choose Groq in the Answer model menu.")

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("Add GROQ_API_KEY to your .env file.")

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
            "messages": [{"role": "user", "content": prompt}],
        },
        timeout=180,
    )

    if not response.ok:
        raise RuntimeError(
            f"Groq returned {response.status_code}: {response.text}"
        )

    return response.json()["choices"][0]["message"]["content"]