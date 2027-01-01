from app.agent.service import chat_with_aura
from app.database.memory import save_memory

user_id = "tia_list_memory_test"

save_memory(user_id, "Prefers Python over Java")
save_memory(user_id, "Preparing for AI engineering internships")

response = chat_with_aura(
    user_id,
    "What do you remember about me?"
)

print("AURA:", response)