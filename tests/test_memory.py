from app.database.memory import (
    create_memory_table,
    save_memory,
    get_memories,
    update_memory,
    delete_memory
)

user_id = "tia_memory_test"

create_memory_table()

print("--- SAVE MEMORY ---")
save_memory(user_id, "Prefers Python over Java")

print("\n--- GET MEMORIES ---")
memories = get_memories(user_id)

for memory in memories:
    print(memory)
    
print("\n--- UPDATE MEMORY ---")

updated = update_memory(
    user_id,
    1,
    "Prefers JavaScript over Python"
)

print("Updated:", updated)

print("\n--- VERIFY UPDATE ---")

for memory in get_memories(user_id):
    print(memory)
    
print("\n--- DELETE MEMORY ---")

deleted = delete_memory(user_id, 1)

print("Deleted:", deleted)

print("\n--- VERIFY DELETION ---")

for memory in get_memories(user_id):
    print(memory)
    
from app.database.memory import format_memories

print("\n--- FORMATTED MEMORIES ---")

print(format_memories(user_id))