"""Ascent Labs - Task 2: Playlist Organizer

Manage a music playlist from the terminal. The playlist is stored in
playlist.json beside this Python file and is loaded on the next run.
"""

import json
import random
from pathlib import Path

# Keep the data file beside this script, even when the script is run
# from a different working directory.
PLAYLIST_FILE = Path(__file__).with_name("playlist.json")


def load_playlist():
    """Load saved song titles. Return an empty list if no save exists."""
    if not PLAYLIST_FILE.exists():
        return []

    try:
        with PLAYLIST_FILE.open("r", encoding="utf-8") as file:
            songs = json.load(file)

        if isinstance(songs, list) and all(
            isinstance(song, str) for song in songs
        ):
            return songs

        print("Warning: The saved playlist has an unexpected format.")
        print("Starting with an empty playlist.")
        return []

    except (json.JSONDecodeError, OSError) as error:
        print(f"Warning: Could not read the saved playlist: {error}")
        print("Starting with an empty playlist.")
        return []


def save_playlist(songs):
    """Save the current playlist to a JSON file."""
    try:
        with PLAYLIST_FILE.open("w", encoding="utf-8") as file:
            json.dump(songs, file, indent=4, ensure_ascii=False)
        print("Playlist saved successfully.")
        return True
    except OSError as error:
        print(f"Error: Could not save the playlist: {error}")
        return False


def show_playlist(songs):
    """Display all songs with their position numbers."""
    print("\n----- YOUR PLAYLIST -----")
    if not songs:
        print("Your playlist is empty. Add some songs first!")
    else:
        for number, song in enumerate(songs, start=1):
            print(f"{number}. {song}")
        print(f"\nTotal songs: {len(songs)}")


def add_song(songs):
    """Ask for a song title and add it to the playlist."""
    title = input("Enter the song title to add: ").strip()

    if not title:
        print("Song title cannot be empty.")
        return

    songs.append(title)
    print(f'Added "{title}" to your playlist.')
    save_playlist(songs)


def remove_song(songs):
    """Remove the first song matching the entered title."""
    if not songs:
        print("Your playlist is empty. Nothing to remove.")
        return

    title = input("Enter the song title to remove: ").strip()
    if not title:
        print("Song title cannot be empty.")
        return

    # casefold() makes the comparison case-insensitive.
    for index, song in enumerate(songs):
        if song.casefold() == title.casefold():
            removed_song = songs.pop(index)
            print(f'Removed "{removed_song}" from your playlist.')
            save_playlist(songs)
            return

    print(f'"{title}" was not found in your playlist.')


def shuffle_playlist(songs):
    """Put the songs in a random order."""
    if len(songs) < 2:
        print("Add at least two songs before shuffling.")
        return

    random.shuffle(songs)
    print("Your playlist has been shuffled!")
    save_playlist(songs)


def sort_playlist(songs):
    """Sort song titles alphabetically, ignoring letter case."""
    if not songs:
        print("Your playlist is empty. Nothing to sort.")
        return

    songs.sort(key=str.casefold)
    print("Your playlist has been sorted alphabetically.")
    save_playlist(songs)


def find_longest_title(songs):
    """Find and display the longest song title (including ties)."""
    if not songs:
        print("Your playlist is empty. Add songs first.")
        return

    longest_length = max(len(song) for song in songs)
    longest_titles = [song for song in songs if len(song) == longest_length]

    print("\n----- LONGEST SONG TITLE -----")
    for title in longest_titles:
        print(f"{title} ({longest_length} characters)")


def display_menu():
    """Show the available playlist actions."""
    print("\n========== PLAYLIST ORGANIZER ==========")
    print("1. Show all songs")
    print("2. Add a song")
    print("3. Remove a song")
    print("4. Shuffle playlist")
    print("5. Sort songs alphabetically")
    print("6. Find the longest song title")
    print("7. Save playlist")
    print("8. Exit")
    print("========================================")


def main():
    """Run the playlist organizer."""
    print("========================================")
    print("       WELCOME TO PLAYLIST ORGANIZER")
    print("========================================")

    playlist = load_playlist()
    if playlist:
        print(f"Loaded {len(playlist)} song(s) from your saved playlist.")
    else:
        print("No saved songs found. Start by adding a song!")

    while True:
        display_menu()
        choice = input("Choose an option (1-8): ").strip()

        if choice == "1":
            show_playlist(playlist)
        elif choice == "2":
            add_song(playlist)
        elif choice == "3":
            remove_song(playlist)
        elif choice == "4":
            shuffle_playlist(playlist)
        elif choice == "5":
            sort_playlist(playlist)
        elif choice == "6":
            find_longest_title(playlist)
        elif choice == "7":
            save_playlist(playlist)
        elif choice == "8":
            save_playlist(playlist)
            print("Thanks for using Playlist Organizer. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
