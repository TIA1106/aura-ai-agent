from app.database.memory import (
    create_memory_table,
    save_memory,
    get_memories
)

create_memory_table()

# Save memories for two different users
save_memory("user_1", "Likes Python")
save_memory("user_2", "Likes JavaScript")

print("--- USER 1 MEMORIES ---")
for memory in get_memories("user_1"):
    print(memory)

print("\n--- USER 2 MEMORIES ---")
for memory in get_memories("user_2"):
    print(memory)