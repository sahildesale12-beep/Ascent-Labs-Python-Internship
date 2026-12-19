"""Campus Slang Dictionary - Ascent Labs Python Internship Task 4."""

import json
from pathlib import Path


DATA_FILE = Path(__file__).with_name("campus_slang.json")

# A few everyday campus and hostel terms to get the dictionary started.
STARTER_TERMS = {
    "Bunk": "To skip a class or lecture, usually with friends.",
    "Proxy": "Marking attendance for a friend who is not present.",
    "Mess": "The dining area where hostel students have their meals.",
    "Day scholar": "A student who travels to college and does not stay in the hostel.",
    "Hostelite": "A student who lives in the college hostel.",
    "Viva": "An oral examination where a student answers questions about a subject or project.",
    "Internals": "Tests or assessments held during the semester, before the final examination.",
    "All-nighter": "Staying awake through the night to study or finish an assignment.",
    "Submission": "The work or assignment that a student has to hand in.",
    "Jugaad": "A quick, creative way to solve a problem using what is available.",
    "CR": "Short for Class Representative, a student who shares information between the class and faculty.",
    "Night canteen": "A food counter or canteen that stays open late for students.",
}


def load_dictionary():
    """Load saved terms, or create the starter dictionary on the first run."""
    if not DATA_FILE.exists():
        terms = STARTER_TERMS.copy()
        save_dictionary(terms)
        return terms

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            terms = json.load(file)

        if not isinstance(terms, dict) or not all(
            isinstance(term, str) and isinstance(meaning, str)
            for term, meaning in terms.items()
        ):
            raise ValueError("The dictionary file has an unexpected format.")

        return terms
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"Could not read the saved dictionary: {error}")
        print("Starting with the built-in terms instead. Your old file is not changed.")
        return STARTER_TERMS.copy()


def save_dictionary(terms):
    """Save all terms so changes are available next time."""
    try:
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(terms, file, indent=4, ensure_ascii=False)
        return True
    except OSError as error:
        print(f"Could not save the dictionary: {error}")
        return False


def find_matching_term(terms, search_text):
    """Return the stored spelling of a term, ignoring letter case."""
    search_text = search_text.strip().casefold()
    for term in terms:
        if term.casefold() == search_text:
            return term
    return None


def search_term(terms):
    term = input("Enter a term to search: ").strip()
    if not term:
        print("Please enter a term to search.\n")
        return

    matched_term = find_matching_term(terms, term)
    if matched_term is None:
        print(f'"{term}" is not in the dictionary yet.')
        print("You can add it using option 2.\n")
    else:
        print(f"{matched_term}: {terms[matched_term]}\n")


def add_term(terms):
    term = input("Enter the new slang term: ").strip()
    if not term:
        print("A term cannot be empty.\n")
        return

    existing_term = find_matching_term(terms, term)
    if existing_term is not None:
        print(f'"{existing_term}" is already in the dictionary. Use Edit to change its meaning.\n')
        return

    meaning = input("Enter its meaning: ").strip()
    if not meaning:
        print("A meaning cannot be empty. The term was not added.\n")
        return

    terms[term] = meaning
    if save_dictionary(terms):
        print(f'Added "{term}" to the dictionary.\n')


def edit_term(terms):
    term = input("Enter the term you want to edit: ").strip()
    matched_term = find_matching_term(terms, term)
    if matched_term is None:
        print(f'"{term}" was not found.\n')
        return

    print(f"Current meaning: {terms[matched_term]}")
    new_meaning = input("Enter the new meaning: ").strip()
    if not new_meaning:
        print("The meaning cannot be empty. Nothing was changed.\n")
        return

    terms[matched_term] = new_meaning
    if save_dictionary(terms):
        print(f'Updated the meaning of "{matched_term}".\n')


def delete_term(terms):
    term = input("Enter the term you want to delete: ").strip()
    matched_term = find_matching_term(terms, term)
    if matched_term is None:
        print(f'"{term}" was not found.\n')
        return

    confirmation = input(f'Delete "{matched_term}"? (y/n): ').strip().casefold()
    if confirmation == "y":
        del terms[matched_term]
        if save_dictionary(terms):
            print(f'Deleted "{matched_term}".\n')
    else:
        print("Delete cancelled.\n")


def display_terms(terms):
    if not terms:
        print("The dictionary is empty. Add a term to get started.\n")
        return

    print("\nCAMPUS SLANG DICTIONARY")
    print("-" * 60)
    for term in sorted(terms, key=str.casefold):
        print(f"{term}: {terms[term]}")
    print("-" * 60)
    print(f"Total terms: {len(terms)}\n")


def show_menu():
    print("=" * 42)
    print("        CAMPUS SLANG DICTIONARY")
    print("=" * 42)
    print("1. Search for a term")
    print("2. Add a new term")
    print("3. Edit a meaning")
    print("4. Delete a term")
    print("5. Display all terms")
    print("6. Exit")


def main():
    terms = load_dictionary()
    print("Welcome! Look up common campus and hostel terms.\n")

    while True:
        show_menu()
        choice = input("Choose an option (1-6): ").strip()
        print()

        if choice == "1":
            search_term(terms)
        elif choice == "2":
            add_term(terms)
        elif choice == "3":
            edit_term(terms)
        elif choice == "4":
            delete_term(terms)
        elif choice == "5":
            display_terms(terms)
        elif choice == "6":
            print("Your dictionary is saved. See you next time!")
            break
        else:
            print("Please choose a number from 1 to 6.\n")


if __name__ == "__main__":
    main()
