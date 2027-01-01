from app.database.memory import (
    save_memory,
    get_memories,
    delete_all_memories
)

user_1 = "delete_test_user_1"
user_2 = "delete_test_user_2"

# Add test memories
save_memory(user_1, "Likes Python")
save_memory(user_1, "Learning LangGraph")

save_memory(user_2, "Likes JavaScript")

# Delete all memories of user 1
deleted = delete_all_memories(user_1)

print("Deleted memories:", deleted)

# Verify both users
print("\nUser 1 memories:", get_memories(user_1))
print("User 2 memories:", get_memories(user_2))