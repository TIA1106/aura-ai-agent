from app.database.memory import save_memory, get_memories

user_id = "tia_duplicate_test"

print("--- DUPLICATE MEMORY TEST ---")

first = save_memory(user_id, "Prefers Python over Java")
second = save_memory(user_id, "Prefers Python over Java")
third = save_memory(user_id, "  prefers python over java  ")

print("First save:", first)
print("Second save:", second)
print("Third save:", third)

print("\nSaved memories:")

for memory in get_memories(user_id):
    print("-", memory[1])