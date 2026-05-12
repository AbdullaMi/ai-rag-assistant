import os

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

def ask_llm(context, question):

    prompt = f"""
    You are an AI assistant.

    Answer ONLY from the provided context.

    If answer is not available,
    say:
    "I could not find relevant information."

    Context:
    {context}

    Question:
    {question}
    """

    completion = client.chat.completions.create(
        model="openai/gpt-3.5-turbo",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return completion.choices[0].message.content