# Ascent Labs – Python Internship Projects (Tasks 1–8)

This folder contains the eight individual Python task programs and one local website that brings the same tasks into a single dashboard.

## What's included

- **Task 1 – Magic 8-Ball:** asks a question and picks a random response in four styles.
- **Task 2 – Playlist Organizer:** add/remove songs, shuffle, sort, find the longest title, and save the playlist to JSON.
- **Task 3 – Tip & Split Calculator:** calculate a tip, split evenly or use individual shares, and show a rounded breakdown.
- **Task 4 – Campus Slang Dictionary:** search, add, edit, delete and list campus terms; saves data to JSON.
- **Task 5 – Digital Diary:** write dated entries, read them, search keywords, view by date, edit and delete; saves to a text file.
- **Task 6 – Live Weather Check:** looks up current conditions from Open-Meteo. An internet connection is required; no weather API key is needed.
- **Task 7 – Password Strength Checker & Generator:** rates length and character variety, gives suggestions, and generates passwords with Python's `secrets` module.
- **Task 8 – AI Chatbot (optional bonus):** calls the Gemini API, keeps recent messages as context, and supports `/clear`, `/help` and `exit`.

The Python programs are in `python_tasks/`. Sample console outputs for Tasks 7 and 8 are in `samples/`.

## Run the website (Windows)

1. Install Python 3.10 or newer.
2. Extract this ZIP file to a normal folder, for example `Downloads\Ascent_Labs_Complete_Project`.
3. Double-click **`run_website.bat`**.
4. The server will print `http://127.0.0.1:8000` in the terminal. Open that address in Chrome or Edge.
5. Keep the black terminal window open while using the website. Press `Ctrl+C` in that window to stop it.

The website server uses only Python's standard library. No `pip install` command is needed.

## Enable the AI chatbot (Task 8)

Tasks 1–7 work without an AI key. Task 8 needs a Gemini API key from Google AI Studio and an internet connection. The provider may apply usage limits or charges; check the current terms and limits in your AI Studio account.

1. Open <https://aistudio.google.com/app/apikey> and create your own API key.
2. In the project folder, make a private `.env` file by copying the example:

   ```powershell
   Copy-Item .env.example .env
   notepad .env
   ```

3. In Notepad, add the key after the equals sign, for example:

   ```text
   GEMINI_API_KEY=PASTE_YOUR_OWN_KEY_HERE
   GEMINI_MODEL=gemini-flash-latest
   ```

4. Save the file, close Notepad, and restart `run_website.bat`.
5. Open the AI Chatbot task. The website will show whether a key was detected.

**Keep `.env` private.** It is excluded by `.gitignore`. Do not upload your real key to GitHub, screenshots, or chat messages. The key is read by `server.py` and is not placed in browser JavaScript.

If your account does not support the default model, set `GEMINI_MODEL` in `.env` to a model currently available to your API key.

## Run individual Python programs

Open PowerShell in the project folder and run (examples):

```powershell
py .\python_tasks\AL_Task_01.py
py .\python_tasks\AL_Task_02.py
py .\python_tasks\AL_Task_03.py
py .\python_tasks\AL_Task_04.py
py .\python_tasks\AL_Task_05.py
py .\python_tasks\AL_Task_06.py
py .\python_tasks\AL_Task_07.py
py .\python_tasks\AL_Task_08.py
```

The task data files `playlist.json` and `campus_slang.json` are already in `python_tasks/`. Task 5 creates `python_tasks/diary.txt` after the first saved entry. Task 8 reads the `.env` file from the project folder or its own folder.

## Website data and privacy

- Playlist, slang dictionary and diary entries are stored in the browser's local storage on the current browser/device.
- Weather searches go directly to the public Open-Meteo APIs.
- Chat messages are sent to the local Python server and then to Gemini only when Task 8 is used and a key is configured.
- Password checking and generation happen in your browser. Passwords entered in the website are not saved or sent to the server.
- This is a local learning project, not a public multi-user hosting setup. Do not expose the local server to the public internet.

## Troubleshooting

- **`py` is not recognized:** install Python from <https://www.python.org/downloads/windows/> and select the option to add Python to PATH.
- **Port 8000 is busy:** close the other local server or set a different port in PowerShell before running `py server.py`, e.g. `$env:PORT="8010"`.
- **Weather is not loading:** check your internet connection and try the city name again.
- **AI chatbot says no key is configured:** check that `.env` is in the main project folder, that the key line is `GEMINI_API_KEY=...`, then stop and restart the server.

## Project note

The website is a browser-based version of the eight task ideas. The separate Python files are retained so the internship tasks can also be reviewed and run individually.
