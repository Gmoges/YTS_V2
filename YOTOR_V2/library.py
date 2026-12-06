
from datetime import date

from storage import (
    load_library,
    save_library,
    load_topics,
    save_topics
)

from progress import record_learning_day


CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
MAGENTA = "\033[95m"
WHITE = "\033[97m"
BOLD = "\033[1m"
RESET = "\033[0m"


# ==========================================
# UPDATE TOPIC DIRECTORY
# ==========================================

def update_topic_directory(library):

    topics_data = load_topics()

    topic_names = sorted(
        library["topics"].keys(),
        key=str.lower
    )

    topics_data["topics"] = topic_names
    topics_data["total_topics"] = len(topic_names)

    save_topics(topics_data)


# ==========================================
# ADD LEARNING NOTES
# ==========================================

def add_learning_notes(progress_data):

    print(CYAN + "\n========== ADD LEARNING NOTES ==========" + RESET)

    topic = input("Topic name: ").strip()

    if not topic:
        print(RED + "Topic cannot be empty." + RESET)
        return

    library = load_library()

    existing_topic = next(
        (
            name for name in library["topics"]
            if name.lower() == topic.lower()
        ),
        None
    )

    if existing_topic:
        topic = existing_topic
    else:
        library["topics"][topic] = {
            "sessions": []
        }

    title = input("Session title: ").strip()

    if not title:
        title = "Learning session"

    print(YELLOW + "\nWrite your learning notes:" + RESET)
    notes = input("> ").strip()

    print(YELLOW + "\nWhat did you learn?" + RESET)
    outcome = input("> ").strip()

    print(YELLOW + "\nWhat can you explain now?" + RESET)
    explain = input("> ").strip()

    print(YELLOW + "\nWhat should you practice?" + RESET)
    practice = input("> ").strip()

    session = {
        "date": date.today().isoformat(),
        "title": title,
        "notes": notes,
        "outcome": outcome,
        "explain": explain,
        "practice": practice
    }

    library["topics"][topic]["sessions"].append(session)

    save_library(library)

    update_topic_directory(library)

    record_learning_day(progress_data)

    print(GREEN + BOLD + "\n[+] LEARNING SESSION SAVED!" + RESET)
    print(f"Topic: {topic}")


# ==========================================
# DISPLAY TOPIC SESSIONS
# ==========================================

def display_topic_sessions(topic, library):

    sessions = library["topics"][topic]["sessions"]

    print(CYAN + f"\n========== {topic.upper()} ==========" + RESET)

    if not sessions:
        print(YELLOW + "No learning sessions found." + RESET)
        return

    for index, session in enumerate(sessions, start=1):

        print(MAGENTA + f"\nSESSION {index}" + RESET)

        print(f"Date: {session.get('date', 'Unknown')}")
        print(f"Title: {session.get('title', '')}")

        print(WHITE + "\nNotes:" + RESET)
        print(session.get("notes", ""))

        print(WHITE + "\nWhat I learned:" + RESET)
        print(session.get("outcome", ""))

        print(WHITE + "\nWhat I can explain:" + RESET)
        print(session.get("explain", ""))

        print(WHITE + "\nWhat I should practice:" + RESET)
        print(session.get("practice", ""))

        print(CYAN + "----------------------------------------" + RESET)


# ==========================================
# SEARCH LEARNING NOTES
# ==========================================

def search_learning_notes():

    print(CYAN + "\n========== SEARCH LEARNING NOTES ==========" + RESET)

    library = load_library()

    if not library["topics"]:
        print(YELLOW + "Your learning library is empty." + RESET)
        return

    keyword = input("Search topic: ").strip().lower()

    if not keyword:
        print(RED + "Search cannot be empty." + RESET)
        return

    matches = [
        topic for topic in library["topics"]
        if keyword in topic.lower()
    ]

    if not matches:
        print(RED + "No matching topics found." + RESET)
        return

    print(GREEN + f"\nFound {len(matches)} matching topic(s):" + RESET)

    for index, topic in enumerate(matches, start=1):
        print(f"{index}. {topic}")

    if len(matches) == 1:
        display_topic_sessions(matches[0], library)
        return

    choice = input("\nEnter topic number to open (0 to cancel): ").strip()

    if not choice.isdigit():
        print(RED + "Invalid selection." + RESET)
        return

    selected = int(choice)

    if selected == 0:
        return

    if 1 <= selected <= len(matches):
        display_topic_sessions(matches[selected - 1], library)
    else:
        print(RED + "Invalid topic number." + RESET)


# ==========================================
# TOPIC DIRECTORY
# ==========================================

def show_topic_directory():

    print(CYAN + "\n========== TOPIC DIRECTORY ==========" + RESET)

    library = load_library()

    update_topic_directory(library)

    topics_data = load_topics()

    print(
        GREEN
        + f"Total unique topics: {topics_data['total_topics']}"
        + RESET
    )

    if not topics_data["topics"]:
        print(YELLOW + "No topics have been added yet." + RESET)
        return

    for index, topic in enumerate(topics_data["topics"], start=1):

        sessions = library["topics"][topic]["sessions"]

        print(f"{index}. {topic} | {len(sessions)} session(s)")


def open_topic_from_directory():

    library = load_library()

    if not library["topics"]:
        print(YELLOW + "No topics available." + RESET)
        return

    show_topic_directory()

    topics = sorted(
        library["topics"].keys(),
        key=str.lower
    )

    choice = input(
        "\nEnter topic number to open (0 to cancel): "
    ).strip()

    if not choice.isdigit():
        print(RED + "Invalid selection." + RESET)
        return

    selected = int(choice)

    if selected == 0:
        return

    if 1 <= selected <= len(topics):
        display_topic_sessions(topics[selected - 1], library)
    else:
        print(RED + "Invalid topic number." + RESET)
