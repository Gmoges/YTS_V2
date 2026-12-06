
from datetime import date, timedelta

from storage import save_progress


GREEN = "\033[92m"
RED = "\033[91m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
MAGENTA = "\033[95m"
WHITE = "\033[97m"
BOLD = "\033[1m"
RESET = "\033[0m"


def get_today():
    return date.today().isoformat()


# ==========================================
# STREAK CALCULATION
# ==========================================

def get_streak(data):

    attendance = data["attendance"]
    protected = set(data.get("protected_days", []))

    today = date.today()
    check_date = today

    if attendance.get(today.isoformat()) is None:
        check_date -= timedelta(days=1)

    streak = 0

    while True:

        day = check_date.isoformat()
        status = attendance.get(day)

        if status == "yes":
            streak += 1

        elif day in protected:
            pass

        else:
            break

        check_date -= timedelta(days=1)

    return streak


# ==========================================
# RECORD A LEARNING DAY
# ==========================================

def record_learning_day(data):

    today = get_today()
    attendance = data["attendance"]
    freeze = data["freeze"]

    previous_day = (
        date.today() - timedelta(days=1)
    ).isoformat()

    # Restore a freeze if a real learning session
    # happens on a previously protected day.
    if today in data.get("protected_days", []):

        data["protected_days"].remove(today)

        freeze["available"] = True

        freeze["used_total"] = max(
            0, freeze["used_total"] - 1
        )

    # Multiple sessions on one day count as one day.
    if attendance.get(today) == "yes":
        save_progress(data)
        return

    attendance[today] = "yes"

    # Do not stack freezes.
    if freeze["available"]:
        save_progress(data)
        return

    if attendance.get(previous_day) == "yes":
        freeze["earning_progress"] += 1
    else:
        freeze["earning_progress"] = 1

    if freeze["earning_progress"] >= 3:

        freeze["available"] = True
        freeze["earned_total"] += 1
        freeze["earning_progress"] = 0

        print(
            MAGENTA + BOLD
            + "\n[+] STRIKE FREEZE EARNED!"
            + RESET
        )

    save_progress(data)


# ==========================================
# DAILY CHECK-IN
# ==========================================

def check_in(data):

    attendance = data["attendance"]
    today = get_today()
    freeze = data["freeze"]

    if today in attendance:

        print(YELLOW + "\n[!] Already checked in today!")

        print(
            WHITE + "Today's answer: "
            + attendance[today].upper() + RESET
        )

        return

    print(CYAN + "\n========== DAILY CHECK-IN ==========" + RESET)

    print(WHITE + "Did you show up to learn today?")
    print(GREEN + "1. YES - I showed up")
    print(RED + "2. NO - I didn't show up")

    choice = input(YELLOW + "\nYour answer: " + RESET).strip()

    if choice == "1":

        record_learning_day(data)

        print(GREEN + BOLD + "\n[+] GOOD JOB! YOU SHOWED UP!" + RESET)

    elif choice == "2":

        if freeze["available"]:

            freeze["available"] = False
            freeze["used_total"] += 1
            freeze["earning_progress"] = 0

            data["protected_days"].append(today)
            attendance[today] = "protected"

            print(
                MAGENTA + BOLD
                + "\n[+] STRIKE FREEZE ACTIVATED!"
                + RESET
            )

            print("Your streak is protected.")

        else:

            attendance[today] = "no"
            freeze["earning_progress"] = 0

            print(RED + "\n[-] You missed today." + RESET)
            print(YELLOW + "Tomorrow is another opportunity." + RESET)

        save_progress(data)

    else:

        print(RED + "\nInvalid choice." + RESET)


# ==========================================
# PROGRESS DASHBOARD
# ==========================================

def show_progress(data):

    attendance = data["attendance"]
    freeze = data["freeze"]

    total = sum(
        1 for status in attendance.values()
        if status == "yes"
    )

    missed = sum(
        1 for status in attendance.values()
        if status == "no"
    )

    protected = len(data.get("protected_days", []))

    streak = get_streak(data)

    today_status = attendance.get(
        get_today(),
        "Not checked in"
    )

    print(CYAN + "\n========== YOTOR PROGRESS ==========" + RESET)

    print(GREEN + f"Learning days:        {total}" + RESET)
    print(RED + f"Missed days:          {missed}" + RESET)
    print(MAGENTA + f"Current streak:       {streak}" + RESET)
    print(YELLOW + f"Protected days:       {protected}" + RESET)

    print(
        MAGENTA
        + f"Freeze available:     {'YES' if freeze['available'] else 'NO'}"
        + RESET
    )

    print(f"Freezes earned:       {freeze['earned_total']}")
    print(f"Freezes used:         {freeze['used_total']}")
    print(f"Progress to freeze:   {freeze['earning_progress']}/3")

    if today_status == "yes":
        print(GREEN + "Today's status:       YES" + RESET)

    elif today_status == "no":
        print(RED + "Today's status:       NO" + RESET)

    elif today_status == "protected":
        print(MAGENTA + "Today's status:       PROTECTED" + RESET)

    else:
        print(YELLOW + "Today's status:       NOT CHECKED IN" + RESET)

    print(CYAN + "====================================" + RESET)


# ==========================================
# ATTENDANCE HISTORY
# ==========================================

def show_history(data):

    attendance = data["attendance"]
    protected = set(data.get("protected_days", []))

    print(CYAN + "\n========== ATTENDANCE HISTORY ==========" + RESET)

    if not attendance:
        print(YELLOW + "No attendance records yet." + RESET)
        return

    for day in sorted(attendance.keys(), reverse=True)[:20]:

        status = attendance[day].upper()

        if day in protected or status == "PROTECTED":

            print(MAGENTA + f"{day} | [F] PROTECTED" + RESET)

        elif status == "YES":

            print(GREEN + f"{day} | [+] YES" + RESET)

        else:

            print(RED + f"{day} | [-] NO" + RESET)

    print(CYAN + "========================================" + RESET)
