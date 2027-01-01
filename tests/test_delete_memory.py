from app.agent.service import chat_with_aura
from app.database.memory import (
    save_memory,
    get_memories
)

user_id = "tia_delete_memory_test"

# Add test memories
save_memory(user_id, "Likes Python")
save_memory(user_id, "Learning LangGraph")

# First request: ask to forget everything
print("\n--- STEP 1: REQUEST DELETION ---")

response = chat_with_aura(
    user_id,
    "Forget everything you remember about me."
)

print("AURA:", response)

# Second request: confirm deletion
print("\n--- STEP 2: CONFIRM DELETION ---")

response = chat_with_aura(
    user_id,
    "Yes, forget everything"
)

print("AURA:", response)

# Verify database
print("\n--- STEP 3: VERIFY ---")

print("Remaining memories:", get_memories(user_id))