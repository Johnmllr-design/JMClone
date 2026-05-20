# main.py
import sys
from memory import Memory
from llm import generate_response
from voice import speak

memory = Memory()

user_input = " ".join(sys.argv[1:])

relevant_memories = memory.search(user_input)

response = generate_response(
    user_input=user_input,
    memories=relevant_memories
)

memory.add(f"User said: {user_input}")
memory.add(f"Assistant replied: {response}")

print(response)
speak(response)