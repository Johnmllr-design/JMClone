from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_response(user_input, memories):
    memory_text = "\n".join(memories)

    prompt = f"""
You are responding as John Miller's personal assistant.
Use the memory context when relevant.

Memory:
{memory_text}

User input:
{user_input}

Respond naturally and concisely.
"""

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return response.output_text