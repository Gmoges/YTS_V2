
from datetime import date, timedelta

from storage import load_library


CYAN = "\033[96m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
MAGENTA = "\033[95m"
RESET = "\033[0m"


def generate_report(progress_data, period):

    today = date.today()

    if period == "weekly":

        start_date = today - timedelta(days=today.weekday())
        end_date = today

        title = "WEEKLY REPORT"

    else:

        start_date = today.replace(day=1)
        end_date = today

        title = "MONTHLY REPORT"

    attendance = progress_data["attendance"]
    protected = set(progress_data.get("protected_days", []))

    learning_days = 0
    missed_days = 0
    protected_days = 0

    current = start_date

    while current <= end_date:

        day = current.isoformat()
        status = attendance.get(day)

        if status == "yes":
            learning_days += 1

        elif day in protected:
            protected_days += 1

        elif status == "no":
            missed_days += 1

        current += timedelta(days=1)

    library = load_library()

    session_count = 0
    topics_studied = set()

    for topic, topic_data in library["topics"].items():

        for session in topic_data["sessions"]:

            session_date = session.get("date", "")

            if start_date.isoformat() <= session_date <= end_date.isoformat():

                session_count += 1
                topics_studied.add(topic)

    print(CYAN + f"\n========== {title} ==========" + RESET)

    print(f"Period: {start_date} to {end_date}")

    print(GREEN + f"\nLearning days:       {learning_days}" + RESET)
    print(RED + f"Missed days:         {missed_days}" + RESET)
    print(MAGENTA + f"Protected days:      {protected_days}" + RESET)

    print(YELLOW + f"Learning sessions:   {session_count}" + RESET)

    print(f"Unique topics:       {len(topics_studied)}")

    print(CYAN + "\nTopics studied:" + RESET)

    if topics_studied:

        for topic in sorted(topics_studied, key=str.lower):
            print(f"- {topic}")

    else:

        print(YELLOW + "No topics recorded in this period." + RESET)

    print(CYAN + "====================================" + RESET)


def weekly_report(progress_data):
    generate_report(progress_data, "weekly")


def monthly_report(progress_data):
    generate_report(progress_data, "monthly")
