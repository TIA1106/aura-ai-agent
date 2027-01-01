from app.agent.nodes import extract_reminder_details

message = "Remind me tomorrow at 6 PM to study DSA."

details = extract_reminder_details(message)

print("Extracted details:")
print(details)

print("Task:", details["task"])
print("Reminder time:", details["reminder_time"])