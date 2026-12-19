"""Ascent Labs - Python Programming Internship
Task 1: Magic 8-Ball

A beginner-friendly command-line program that answers a user's question
with a randomly selected response. The user can keep asking questions
until they type 'quit'.
"""

import random


# Each category contains possible answers for the Magic 8-Ball.
RESPONSES = {
    "1": (
        "Classic",
        [
            "It is certain.",
            "Without a doubt.",
            "Yes, definitely!",
            "You can count on it.",
            "Most likely.",
            "Outlook looks good.",
            "Reply hazy, try again.",
            "Ask again later.",
            "Cannot predict that right now.",
            "Don't count on it.",
            "My reply is no.",
            "Very doubtful.",
        ],
    ),
    "2": (
        "Funny",
        [
            "Only if you bring snacks!",
            "The universe says: LOL, maybe.",
            "Ask your Wi-Fi router. It knows everything.",
            "My crystal ball needs charging. Try again!",
            "Absolutely... said no one ever.",
            "The stars are busy watching Netflix.",
        ],
    ),
    "3": (
        "Serious",
        [
            "Consider the facts before deciding.",
            "There is not enough information yet.",
            "The outcome depends on your next step.",
            "Pause and evaluate your options.",
            "A careful plan can improve your chances.",
            "Give yourself time before making the decision.",
        ],
    ),
    "4": (
        "Motivational",
        [
            "Believe in yourself and take the first step!",
            "Your effort can change the outcome.",
            "Keep going. Progress takes time.",
            "You are more capable than you think!",
            "Turn your plan into action today.",
            "Small steps can lead to big achievements.",
        ],
    ),
}


def choose_category():
    """Display the answer styles and return the selected category's answers."""
    print("\nChoose an answer style:")
    for key, (name, _answers) in RESPONSES.items():
        print(f"{key}. {name}")
    print("Press Enter for Classic.")

    choice = input("Your choice (1-4): ").strip()

    if choice == "":
        choice = "1"

    if choice not in RESPONSES:
        print("Invalid choice. Classic answers will be used.")
        choice = "1"

    category_name, answers = RESPONSES[choice]
    return category_name, answers


def main():
    """Run the Magic 8-Ball until the user chooses to quit."""
    print("=" * 46)
    print("          WELCOME TO THE MAGIC 8-BALL")
    print("=" * 46)
    print("Ask a question and let the computer choose an answer!")
    print("Type 'quit' whenever you want to stop.\n")

    while True:
        question = input("Ask your question: ").strip()

        # Stop the program when the user types 'quit'.
        if question.lower() == "quit":
            print("\nThanks for playing the Magic 8-Ball. Goodbye!")
            break

        # Do not continue if the user enters an empty question.
        if not question:
            print("Please enter a question before continuing.")
            continue

        category_name, answers = choose_category()
        random_answer = random.choice(answers)

        print(f"\nYour question: {question}")
        print(f"Answer style: {category_name}")
        print(f"Magic 8-Ball says: {random_answer}")
        print("-" * 46)


if __name__ == "__main__":
    main()
