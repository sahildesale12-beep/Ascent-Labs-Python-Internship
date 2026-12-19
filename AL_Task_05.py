"""Ascent Labs - Task 5: Digital Diary

A small command-line diary that stores dated entries in a local text file.
Each line in diary.txt is a JSON record, which keeps multi-line entries safe
while still making the file ordinary UTF-8 text.
"""

import json
from datetime import date, datetime
from pathlib import Path

DIARY_FILE = Path(__file__).with_name("diary.txt")
DATE_FORMAT = "%Y-%m-%d"


def load_entries():
    """Read diary entries from the text file."""
    entries = []
    if not DIARY_FILE.exists():
        return entries

    with DIARY_FILE.open("r", encoding="utf-8") as diary:
        for line_number, line in enumerate(diary, start=1):
            if not line.strip():
                continue
            try:
                entry = json.loads(line)
                if isinstance(entry, dict) and {"id", "date", "title", "body"}.issubset(entry):
                    entries.append(entry)
                else:
                    print(f"Note: skipped an incomplete diary record on line {line_number}.")
            except json.JSONDecodeError:
                print(f"Note: skipped a damaged diary record on line {line_number}.")
    return entries


def save_entries(entries):
    """Rewrite the text file after an edit or delete."""
    with DIARY_FILE.open("w", encoding="utf-8") as diary:
        for entry in entries:
            diary.write(json.dumps(entry, ensure_ascii=False) + "\n")


def next_entry_id(entries):
    """Return the next simple numeric ID."""
    return max((int(entry.get("id", 0)) for entry in entries), default=0) + 1


def ask_for_date(prompt, default_today=True):
    """Ask for a date in YYYY-MM-DD format."""
    while True:
        value = input(prompt).strip()
        if not value and default_today:
            return date.today().isoformat()
        try:
            return datetime.strptime(value, DATE_FORMAT).date().isoformat()
        except ValueError:
            print("Please enter a valid date in YYYY-MM-DD format (example: 2026-12-13).")


def read_multiline_body():
    """Read a multi-line entry; a single dot ends the entry."""
    print("Write your entry below. Press Enter after each line.")
    print("Type a single '.' on a new line when you are finished:")
    lines = []
    while True:
        line = input()
        if line == ".":
            break
        lines.append(line)
    return "\n".join(lines).strip()


def display_entry(entry):
    """Print one diary entry in a readable format."""
    print("\n" + "-" * 58)
    print(f"Entry #{entry['id']}  |  {entry['date']}")
    print(f"{entry['title']}")
    print("-" * 58)
    print(entry['body'] or "(No written content)")
    print("-" * 58)


def add_entry(entries):
    """Create and save a new dated diary entry."""
    print("\nNEW DIARY ENTRY")
    entry_date = ask_for_date("Date (YYYY-MM-DD, press Enter for today): ")
    title = input("Give this entry a short title: ").strip()
    while not title:
        print("The title cannot be empty.")
        title = input("Give this entry a short title: ").strip()

    body = read_multiline_body()
    if not body:
        print("Entry was not saved because it was empty.")
        return

    entry = {
        "id": next_entry_id(entries),
        "date": entry_date,
        "title": title,
        "body": body,
        "created_at": datetime.now().isoformat(timespec="seconds"),
    }
    entries.append(entry)
    with DIARY_FILE.open("a", encoding="utf-8") as diary:
        diary.write(json.dumps(entry, ensure_ascii=False) + "\n")
    print("Your diary entry has been saved.")


def view_all_entries(entries):
    """Display every entry, newest date first."""
    if not entries:
        print("\nYour diary is empty. Write your first entry using option 1.")
        return
    print(f"\nYou have {len(entries)} saved entr{'y' if len(entries) == 1 else 'ies'}.")
    for entry in sorted(entries, key=lambda item: (item["date"], item["id"]), reverse=True):
        display_entry(entry)


def search_entries(entries):
    """Search titles and entry text without caring about letter case."""
    keyword = input("Enter a word or phrase to search for: ").strip().casefold()
    if not keyword:
        print("Please enter a search word.")
        return
    matches = [entry for entry in entries
               if keyword in entry["title"].casefold() or keyword in entry["body"].casefold()]
    if not matches:
        print(f'No diary entries found for "{keyword}".')
        return
    print(f"\nFound {len(matches)} matching entr{'y' if len(matches) == 1 else 'ies'}:")
    for entry in sorted(matches, key=lambda item: (item["date"], item["id"]), reverse=True):
        display_entry(entry)


def view_by_date(entries):
    """Show entries saved for one specific date and list available dates."""
    if not entries:
        print("Your diary is empty. There are no saved dates to show.")
        return

    available_dates = sorted({entry["date"] for entry in entries}, reverse=True)
    print("\nDates with saved entries:")
    for saved_date in available_dates:
        count = sum(1 for entry in entries if entry["date"] == saved_date)
        print(f"  {saved_date}  ({count} entr{'y' if count == 1 else 'ies'})")

    chosen_date = ask_for_date("\nEnter a date to open (YYYY-MM-DD): ", default_today=False)
    matches = [entry for entry in entries if entry["date"] == chosen_date]
    if not matches:
        print(f"There are no entries saved for {chosen_date}.")
        return
    for entry in sorted(matches, key=lambda item: item["id"]):
        display_entry(entry)


def find_entry(entries, entry_id):
    """Find an entry by its numeric ID."""
    return next((entry for entry in entries if str(entry["id"]) == entry_id), None)


def edit_entry(entries):
    """Edit the date, title, or body of an existing entry."""
    if not entries:
        print("There are no entries to edit yet.")
        return
    view_all_entries(entries)
    entry_id = input("Enter the ID of the entry to edit: ").strip()
    entry = find_entry(entries, entry_id)
    if entry is None:
        print("No entry found with that ID.")
        return

    print("Press Enter to keep the current value.")
    new_date = input(f"Date [{entry['date']}]: ").strip()
    if new_date:
        try:
            entry["date"] = datetime.strptime(new_date, DATE_FORMAT).date().isoformat()
        except ValueError:
            print("Invalid date. The original date has been kept.")

    new_title = input(f"Title [{entry['title']}]: ").strip()
    if new_title:
        entry["title"] = new_title

    print("Current entry text:")
    print(entry["body"])
    change_body = input("Replace the entry text? (y/n): ").strip().casefold()
    if change_body == "y":
        new_body = read_multiline_body()
        if new_body:
            entry["body"] = new_body
        else:
            print("The entry text was left unchanged because the replacement was empty.")

    save_entries(entries)
    print("Your changes have been saved.")


def delete_entry(entries):
    """Delete one entry after confirmation."""
    if not entries:
        print("There are no entries to delete yet.")
        return
    view_all_entries(entries)
    entry_id = input("Enter the ID of the entry to delete: ").strip()
    entry = find_entry(entries, entry_id)
    if entry is None:
        print("No entry found with that ID.")
        return
    confirm = input(f"Delete '{entry['title']}'? (y/n): ").strip().casefold()
    if confirm == "y":
        entries.remove(entry)
        save_entries(entries)
        print("The entry has been deleted.")
    else:
        print("Delete cancelled.")


def show_menu():
    print("\n" + "=" * 42)
    print("              DIGITAL DIARY")
    print("=" * 42)
    print("1. Write a new entry")
    print("2. Read all entries")
    print("3. Search entries by keyword")
    print("4. View entries by date")
    print("5. Edit an entry")
    print("6. Delete an entry")
    print("7. Exit")


def main():
    """Run the digital diary menu."""
    entries = load_entries()
    print("Welcome to your Digital Diary.")
    print(f"{len(entries)} saved entr{'y' if len(entries) == 1 else 'ies'} loaded.")
    print(f"Diary file: {DIARY_FILE.name}")

    while True:
        show_menu()
        choice = input("Choose an option (1-7): ").strip()
        if choice == "1":
            add_entry(entries)
        elif choice == "2":
            view_all_entries(entries)
        elif choice == "3":
            search_entries(entries)
        elif choice == "4":
            view_by_date(entries)
        elif choice == "5":
            edit_entry(entries)
        elif choice == "6":
            delete_entry(entries)
        elif choice == "7":
            print("Your diary is safe. See you next time!")
            break
        else:
            print("Please choose a number from 1 to 7.")


if __name__ == "__main__":
    main()
