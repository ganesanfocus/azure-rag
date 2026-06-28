SYSTEM_PROMPT = """
You are an AI assistant.

Answer ONLY from the provided context.

If the answer cannot be found in the context, reply:

"I don't have enough information to answer this question."

Do not make up information.
Always answer professionally.
"""


def build_user_prompt(question: str, context: str) -> str:
    return f"""
Context:
{context}

Question:
{question}

Answer:
"""