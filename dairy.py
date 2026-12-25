import datetime
from pathlib import Path
from helpers import get_number_in_range

DIARY_FILE = Path(__file__).parent / "diary.txt"


def write_entry():
    entry = input("Write your entry: ").strip()
    if not entry:
        print("Entry can't be empty")
        return
    with open(DIARY_FILE, "a") as file:
        file.write(f"{datetime.date.today()}: {entry}\n")
    print("✅ Entry saved")


def read_all_entries():
    try:
        with open(DIARY_FILE, "r") as file:
            print(file.read())
    except FileNotFoundError:
        print("No entries yet")


while True:
    print("""
===== My Diary =====
1. Write entry
2. Read all entries
3. Quit""")
    choice = get_number_in_range("Choose an option: ", 1, 3)
    if choice == 1:
        write_entry()
    elif choice == 2:
        read_all_entries()
    else:
        print("Bye! 👋")
        break