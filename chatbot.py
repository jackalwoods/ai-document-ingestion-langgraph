import ollama
from retrieval import get_context

def ask_question(query):
    context = get_context(query)

    prompt = f"""
    You are a credit agreement expert.

    Context:
    {context}

    Question:
    {query}

    Answer clearly:
    """

    response = ollama.chat(
        model="tinyllama",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]


