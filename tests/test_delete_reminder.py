from app.agent.service import chat_with_aura

user_id = "tia_reminder_test"

response = chat_with_aura(
    user_id,
    "Delete reminder 3."
)

print("AURA:", response)

print("\n--- VERIFY REMAINING REMINDERS ---")

response = chat_with_aura(
    user_id,
    "Show me my reminders."
)

print("AURA:", response)