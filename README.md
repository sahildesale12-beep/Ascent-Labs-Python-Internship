# Ascent Labs – Python Internship Projects (Tasks 1–8)

This repository contains the Python projects I worked on during my internship with **Ascent Labs**. I built them to practise Python step by step, starting with basic input and random choices and moving on to file handling, APIs, password tools and a small AI chatbot.

Tasks **1–7** are the main internship projects. **Task 8 is an optional bonus project.** I have also included a local website that brings the eight project ideas together in one dashboard, so they can be explored from a browser as well as run individually from the terminal.

## Projects at a glance

| Task | Project | What it does |
|---|---|---|
| 1 | **Magic 8-Ball** | Takes a question and returns a random answer. It has Classic, Funny, Serious and Motivational answer styles. |
| 2 | **Playlist Organizer** | Lets you add, remove, shuffle, sort and display songs, and find the longest song title. The playlist is saved in a JSON file. |
| 3 | **Tip & Split Calculator** | Calculates a tip and splits a bill equally or using different shares for each person. It checks the totals and handles rounding to paise. |
| 4 | **Campus Slang Dictionary** | Lets you search, add, edit, delete and list campus terms. Searches ignore letter case, and entries are saved in JSON. |
| 5 | **Digital Diary** | Lets you write dated entries, read them, search by keyword, view entries by date, edit them and delete them. Entries are saved locally. |
| 6 | **Live Weather Check** | Looks up current weather for one or more cities, showing conditions, temperature, feels-like temperature, humidity, wind and precipitation. |
| 7 | **Password Strength Checker & Generator** | Checks a password and gives suggestions, or generates a password with selected character types and length. |
| 8 | **AI Chatbot (Bonus)** | Sends messages to the Gemini API, keeps recent conversation context and supports `/help`, `/clear` and `exit`. |

## Project structure

The repository may contain the individual task files at the top level as well as the complete website project folder. The complete project folder contains the following files:

```text
AL_Complete_Project_Web/
├── server.py
├── run_website.bat
├── .env.example
├── .gitignore
├── README.md
├── START_HERE.txt
├── website/
│   ├── index.html
│   ├── styles.css
│   └── app.js
├── python_tasks/
│   ├── AL_Task_01.py
│   ├── AL_Task_02.py
│   ├── AL_Task_03.py
│   ├── AL_Task_04.py
│   ├── AL_Task_05.py
│   ├── AL_Task_06.py
│   ├── AL_Task_07.py
│   ├── AL_Task_08.py
│   ├── playlist.json
│   └── campus_slang.json
└── samples/
    ├── AL_Task_07_Sample_Output.txt
    └── AL_Task_08_Sample_Output.txt
```

If your folder has a slightly different name, use that name in place of `AL_Complete_Project_Web` in the commands below.

## Requirements

- Windows, macOS or Linux.
- Python **3.10 or newer**.
- A web browser for the combined dashboard.
- An internet connection for Task 6 and Task 8.
- A Gemini API key for Task 8 only.

The Python programs and the local website server use Python's standard library. There is no `pip install` step required for the supplied versions.

## Run the individual Python tasks

Open PowerShell or a terminal in the repository folder. If the standalone files are in `AL_Complete_Project_Web/python_tasks/`, move into that directory first:

```powershell
cd .\AL_Complete_Project_Web\python_tasks
```

Then run the task you want:

```powershell
py .\AL_Task_01.py
py .\AL_Task_02.py
py .\AL_Task_03.py
py .\AL_Task_04.py
py .\AL_Task_05.py
py .\AL_Task_06.py
py .\AL_Task_07.py
py .\AL_Task_08.py
```

Run one command at a time. If you already have the task files in the repository's top-level folder, you can run them from there instead, for example `py .\AL_Task_01.py`.

### Files created or updated by the tasks

- **Task 2:** `playlist.json` stores the playlist and is created or updated beside `AL_Task_02.py`.
- **Task 4:** `campus_slang.json` stores dictionary terms and is created or updated beside `AL_Task_04.py`.
- **Task 5:** `diary.txt` stores diary entries and is created beside `AL_Task_05.py` when the program saves an entry.
- **Task 8:** reads the private `.env` file from the task folder or its parent folder to find the Gemini API key.

Keep the data files in the same folder as their matching Python program so the programs can find them.

## Run the combined website

The website is a local dashboard for exploring the project features in a browser. It is not automatically published online just because the source code is on GitHub.

### Windows

1. Open the `AL_Complete_Project_Web` folder.
2. Double-click `run_website.bat`.
3. Keep the terminal window open while using the site.
4. Open this address in your browser: http://127.0.0.1:8000

You can also start it from PowerShell:

```powershell
cd .\AL_Complete_Project_Web
py .\server.py
```

To stop the local server, return to the terminal and press `Ctrl + C`.

The local server uses Python's standard library, so installing extra Python packages is not needed for the supplied website.

## Set up the optional AI chatbot (Task 8)

Task 8 needs a Gemini API key and an internet connection. Tasks 1–7 do not need a Gemini key.

1. Open [Google AI Studio](https://aistudio.google.com/app/apikey) and create your own API key.
2. In the `AL_Complete_Project_Web` folder, copy the example environment file:

   ```powershell
   Copy-Item .env.example .env
   ```

3. Open `.env` in Notepad:

   ```powershell
   notepad .env
   ```

4. Add your key and save the file:

   ```text
   GEMINI_API_KEY=PASTE_YOUR_OWN_KEY_HERE
   GEMINI_MODEL=gemini-flash-latest
   ```

5. Restart the website or run `AL_Task_08.py` again.

The model name shown is the default used by this project. If it is unavailable for your API key, change `GEMINI_MODEL` to a model that your Google AI Studio account currently supports.

**Keep your API key private.** Do not commit your real `.env` file to GitHub, paste it into chat, or include it in screenshots. Commit `.env.example` instead. The `.gitignore` file is included to help keep `.env` out of Git.

API availability, rate limits and any charges depend on the provider and the account being used. Check the current details in Google AI Studio.

## Notes about the website version

- The website's playlist, campus dictionary and diary data are stored in the browser's local storage on that browser and device. They are separate from the JSON and text files used by the command-line programs.
- Weather searches use the public Open-Meteo geocoding and weather services. No weather API key is needed, but an internet connection is required.
- The AI chatbot sends messages through the local Python server to Gemini when a key is configured.
- Password checking and password generation in the website happen in the browser. Passwords entered there are not saved or sent to the server.
- This is a local learning project, not a secured multi-user production website. Do not expose the local server directly to the public internet.

## What I learned

Working through these tasks helped me practise Python basics such as variables, conditions, loops, lists, dictionaries and functions. I also got experience with saving data in files, working with JSON, handling user input, using an API and connecting a Python program to an AI service. The projects gave me a chance to learn from setup issues and errors while making each program more useful.

## Future improvements

There are plenty of things I would like to add with more time, such as a graphical interface for the individual programs, more playlist organisation options, extra diary features, a longer weather forecast and improved chatbot conversation storage.

---

**Internship:** Ascent Labs – Python Programming Internship  
**Projects:** Tasks 1–7 (core) and Task 8 (optional bonus)
