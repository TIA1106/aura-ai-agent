from app.agent.service import chat_with_aura

user_id = "tia_reminder_test"

print("--- UPDATE REMINDER TEST ---")

response = chat_with_aura(
    user_id,
    "Move reminder 4 to tomorrow at 7 PM."
)

print("AURA:", response)

print("\n--- VERIFY UPDATED REMINDER ---")

response = chat_with_aura(
    user_id,
    "Show me my reminders."
)

print("AURA:", response)