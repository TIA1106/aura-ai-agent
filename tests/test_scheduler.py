from app.database.reminders import (
    get_due_reminders,
    save_reminder,
    create_reminders_table,
    mark_reminder_completed
)
from datetime import datetime, timedelta

user_id = "tia_scheduler_test"

create_reminders_table()

past_time = (
    datetime.now().astimezone() - timedelta(minutes=2)
).isoformat()

save_reminder(user_id, "Test scheduler", past_time)

due_reminders = get_due_reminders()

print("--- DUE REMINDERS ---")

for reminder in due_reminders:
    print(reminder)
    mark_reminder_completed(reminder[0])
    
print("\n--- CHECKING REMINDER STATUS ---")

from app.database.reminders import get_reminders

reminders = get_reminders(user_id)

for reminder in reminders:
    print(reminder)