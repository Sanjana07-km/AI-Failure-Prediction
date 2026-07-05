import ollama


def ask_llm(question, context):

    prompt = f"""
You are an expert maintenance engineer.

Context:

{context}

Question:

{question}

Answer professionally.
"""

    response = ollama.chat(
        model="phi3:mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]