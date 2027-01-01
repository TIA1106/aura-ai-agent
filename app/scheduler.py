from apscheduler.schedulers.background import BackgroundScheduler

from app.database.reminders import (
    get_due_reminders,
    mark_reminder_completed
)


def check_reminders():
    due_reminders = get_due_reminders()

    for reminder in due_reminders:
        reminder_id, user_id, task, reminder_time = reminder

        print(f"\nAURA REMINDER for {user_id}: {task}")

        mark_reminder_completed(reminder_id)


scheduler = BackgroundScheduler()


def start_scheduler():
    scheduler.add_job(
        check_reminders,
        trigger="interval",
        seconds=30,
        id="reminder_checker",
        replace_existing=True
    )

    scheduler.start()
    print("AURA reminder scheduler started!")