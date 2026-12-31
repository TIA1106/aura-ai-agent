from app.agent.service import chat_with_aura

user_id = "tia_test"

response1 = chat_with_aura(
    user_id,
    "Hi, my name is Tia."
)

print("AURA:", response1)

response2 = chat_with_aura(
    user_id,
    "What is my name?"
)

print("AURA:", response2)

print("\n--- VALIDATION TEST ---")

try:
    chat_with_aura("tia_test", "")
except ValueError as e:
    print("Validation:", e)