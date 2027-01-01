from app.agent.service import chat_with_aura

user_id = "tia_reminder_test"

print("--- CREATE REMINDER TEST ---")

response = chat_with_aura(
    user_id,
    "Remind me tomorrow at 6 PM to study DSA."
)

print("AURA:", response)

print("\n--- LIST REMINDERS TEST ---")

response = chat_with_aura(
    user_id,
    "Show me my reminders."
)

print("AURA:", response)

from app.database.reminders import delete_reminder

print("\n--- DELETE REMINDER TEST ---")

deleted = delete_reminder("tia_reminder_test", 2)

print("Deleted:", deleted)

from app.database.reminders import update_reminder

print("\n--- UPDATE REMINDER TEST ---")

updated = update_reminder(
    "tia_reminder_test",
    4,
    "2027-01-02T19:00:00+05:30"
)

print("Updated:", updated)