

import json
import random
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


def save_diary():
    with open("diary.json", "w") as file:
        json.dump(diary_entries, file, indent=4)


def write_entry():
    print("\nWrite your diary entry for today:")
    entry = input().strip()

    if entry:
        today = str(date.today())

        diary_entries.append({
            "date": today,
            "entry": entry
        })

        save_diary()
        print("Your entry has been saved!")

    else:
        print("Empty entries cannot be saved!")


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

    if keyword == "":
        print("Please enter a keyword!")
        return

    found = False

    for item in diary_entries:
        if keyword in item["entry"].lower():
            print(f"\nDate: {item['date']}")
            print(item["entry"])
            found = True

    if not found:
        print("No entries containing that keyword were found.")


def view_by_date():
    search_date = input("Enter the date (YYYY-MM-DD): ").strip()

    found = False

    for item in diary_entries:
        if item["date"] == search_date:
            print("\nDate:", item["date"])
            print(item["entry"])
            found = True

    if not found:
        print("No entries found for this date!")


def edit_entry():
    view_entries()

    if len(diary_entries) == 0:
        return

    try:
        choice = int(input("\nEnter the entry number you want to edit: ")) - 1

        if 0 <= choice < len(diary_entries):
            print("Current entry:")
            print(diary_entries[choice]["entry"])

            new_entry = input("Enter your updated entry: ").strip()

            if new_entry:
                diary_entries[choice]["entry"] = new_entry
                save_diary()
                print("Your entry has been updated!")
            else:
                print("Entry cannot be empty!")

        else:
            print("Invalid entry number!")

    except ValueError:
        print("Please enter a valid number!")


def delete_entry():
    view_entries()

    if len(diary_entries) == 0:
        return

    try:
        choice = int(input("\nEnter the entry number you want to delete: ")) - 1

        if 0 <= choice < len(diary_entries):
            confirmation = input("Are you sure you want to delete this entry? (yes/no): ")

            if confirmation.lower() == "yes":
                removed_entry = diary_entries.pop(choice)
                save_diary()
                print("Entry deleted successfully!")
            else:
                print("Deletion cancelled.")

        else:
            print("Invalid entry number!")

    except ValueError:
        print("Please enter a valid number!")


def random_memory():
    if len(diary_entries) == 0:
        print("You don't have any memories saved yet!")
    else:
        memory = random.choice(diary_entries)

        print("\n------- RANDOM MEMORY -------")
        print("A little memory from your diary:")
        print("Date:", memory["date"])
        print(memory["entry"])
        print("-----------------------------")

write_entry()


while True:
    print("\n------- DIGITAL DIARY -------")
    print("1. View all entries")
    print("2. Search entries by keyword")
    print("3. View entries by date")
    print("4. Edit an entry")
    print("5. Delete an entry")
    print("6. Surprise me with a random memory!")
    print("7. Quit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        view_entries()

    elif choice == "2":
        search_entries()

    elif choice == "3":
        view_by_date()

    elif choice == "4":
        edit_entry()

    elif choice == "5":
        delete_entry()

    elif choice == "6":
        random_memory()

    elif choice == "7":
        print("Your diary is saved. Goodbye!")
        break

    else:
        print("Invalid choice! Please select between 1 and 7.")
