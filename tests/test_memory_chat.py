from app.agent.service import chat_with_aura
from app.database.memory import save_memory

user_id = "tia_memory_chat_test"

save_memory(user_id, "My name is Tia")
save_memory(user_id, "I am studying B.Tech CSE (AI)")

print("--- MEMORY TEST ---")

response = chat_with_aura(
    user_id,
    "What is my name and what am I studying?"
)

print("AURA:", response)