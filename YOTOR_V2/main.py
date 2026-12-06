
import os

from storage import (
    initialize_storage,
    load_progress
)

from progress import (
    check_in,
    show_progress,
    show_history
)

from library import (
    add_learning_notes,
    search_learning_notes,
    show_topic_directory,
    open_topic_from_directory
)

from reports import (
    weekly_report,
    monthly_report
)


# ==========================================
# YOTOR V2 - NEON EDITION
# ==========================================

GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
MAGENTA = "\033[95m"
WHITE = "\033[97m"
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"


# ==========================================
# DASHBOARD
# ==========================================

def banner():

    print(GREEN + BOLD + r"""
 __   __  ____ _____ ___  ____
 \ \ / / / __ \_   _/ _ \|  _ \
  \ V / | |  | || || | | | |_) |
   | |  | |  | || || | | |  _ <
   |_|   \____/ |_||_| |_|_| \_\
    """ + RESET)

    print(CYAN + "========================================")
    print(YELLOW + BOLD + "         SHOW UP. NEVER GIVE UP.")
    print(CYAN + "========================================" + RESET)


# ==========================================
# STRIKE FREEZE INFORMATION
# ==========================================

def show_freeze(data):

    freeze = data["freeze"]

    print(MAGENTA + "\n========== STRIKE FREEZE ==========" + RESET)

    if freeze["available"]:
        print(GREEN + BOLD + "You have 1 available freeze!" + RESET)

    else:
        print(YELLOW + "No freeze currently available." + RESET)

    print(f"Total freezes earned: {freeze['earned_total']}")
    print(f"Total freezes used:   {freeze['used_total']}")

    print(
        f"Learning days toward next freeze: "
        f"{freeze['earning_progress']}/3"
    )

    print("\nRULES:")
    print("1. Learn 3 consecutive calendar days to earn a freeze.")
    print("2. You can hold only 1 freeze at a time.")
    print("3. A freeze automatically protects one missed day.")
    print("4. A protected day does not add a learning strike.")
    print("5. Earn another freeze after 3 new consecutive learning days.")

    print(CYAN + "===================================" + RESET)


# ==========================================
# MAIN PROGRAM
# ==========================================

def main():

    initialize_storage()

    data = load_progress()

    while True:

        os.system("cls" if os.name == "nt" else "clear")

        print("\n")
        banner()

        print(GREEN + "1.  " + WHITE + "Daily Check-in")
        print(CYAN + "2.  " + WHITE + "My Progress")
        print(MAGENTA + "3.  " + WHITE + "Attendance History")
        print(YELLOW + "4.  " + WHITE + "Strike Freeze")

        print(CYAN + "----------------------------------------")

        print(GREEN + "5.  " + WHITE + "Add Learning Notes")
        print(GREEN + "6.  " + WHITE + "Search Learning Notes")
        print(GREEN + "7.  " + WHITE + "Topic Directory")

        print(CYAN + "----------------------------------------")

        print(MAGENTA + "8.  " + WHITE + "Weekly Report")
        print(MAGENTA + "9.  " + WHITE + "Monthly Report")

        print(RED + "10. " + WHITE + "Exit")

        print(CYAN + "========================================" + RESET)

        choice = input(YELLOW + "Choose an option: " + RESET).strip()

        if choice == "1":
            check_in(data)

        elif choice == "2":
            show_progress(data)

        elif choice == "3":
            show_history(data)

        elif choice == "4":
            show_freeze(data)

        elif choice == "5":
            add_learning_notes(data)

        elif choice == "6":
            search_learning_notes()

        elif choice == "7":
            open_topic_from_directory()

        elif choice == "8":
            weekly_report(data)

        elif choice == "9":
            monthly_report(data)

        elif choice == "10":

            print(GREEN + BOLD + "\nKeep showing up, YOTOR!" + RESET)
            print(CYAN + "Your journey continues. See you tomorrow." + RESET)

            break

        else:
            print(RED + "\nInvalid option. Try again." + RESET)

        input(WHITE + "\nPress ENTER to continue..." + RESET)


if __name__ == "__main__":
    main()
