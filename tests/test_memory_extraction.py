from app.agent.service import chat_with_aura
from app.database.memory import get_memories

user_id = "tia_auto_memory_test"

message = """
I prefer Python over Java.
I am preparing for AI engineering internships.
"""

print("--- AUTOMATIC MEMORY TEST ---")

response = chat_with_aura(user_id, message)

print("\nAURA:", response)

print("\n--- SAVED MEMORIES ---")

memories = get_memories(user_id)

for memory in memories:
    print("-", memory[1])