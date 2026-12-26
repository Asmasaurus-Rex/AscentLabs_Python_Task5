
import json
from datetime import date

diary_entries = []

try:
    with open("diary.json", "r") as file:
        diary_entries = json.load(file)
    print("Your previous diary entries have been loaded!")

except FileNotFoundError:
    print("Welcome! This is your new diary.")

except json.JSONDecodeError:
    print("Could not read your diary file. Starting with an empty diary.")

print("\nWrite your diary entry for today:")
entry = input()

if entry.strip():
    today = str(date.today())

    diary_entries.append({
        "date": today,
        "entry": entry
    })

    with open("diary.json", "w") as file:
        json.dump(diary_entries, file, indent=4)

    print("Your entry has been saved!")

else:
    print("Empty entries cannot be saved.")

def view_entries():
    if len(diary_entries) == 0:
        print("Your diary is empty!")
    else:
        print("\n------- YOUR DIARY -------")

        for i, item in enumerate(diary_entries):
            print(f"\nEntry {i + 1}")
            print(f"Date: {item['date']}")
            print(item['entry'])

def search_entries():
    keyword = input("Enter a keyword to search for: ").strip().lower()

    found = False

    for item in diary_entries:
        if keyword in item["entry"].lower():
            print(f"\nDate: {item['date']}")
            print(item["entry"])
            found = True

    if not found:
        print("No entries containing that keyword were found.")

while True:
    print("\n------- DIGITAL DIARY -------")
    print("1. View all entries")
    print("2. Search entries")
    print("3. Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        view_entries()

    elif choice == "2":
        search_entries()

    elif choice == "3":
        print("Your diary is saved. Goodbye!")
        break

    else:
        print("Invalid choice!")
