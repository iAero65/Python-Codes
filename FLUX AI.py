import os
import subprocess
import webbrowser
import datetime
import pyttsx3 as pt

def say(text):
    engine = pt.init()
    engine.say(text)
    engine.runAndWait()

print("=" * 40)
print("                FLUX AI")
print("=" * 40)

# ---------- FILE SEARCH ----------
def find_file(filename):
    drives = []

    for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        drive = f"{letter}:\\"
        if os.path.exists(drive):
            drives.append(drive)

    matches = []

    for drive in drives:
        print(f"Scanning {drive}...")
        try:
            for root, dirs, files in os.walk(drive):
                try:
                    for file in files:
                        if filename.lower() in file.lower():
                            matches.append(os.path.join(root, file))
                except:
                    pass
        except:
            pass

    return matches


# ---------- OPEN FILE ----------
def open_file(path):
    try:
        os.startfile(path)
        print("AI: Opened successfully.")
    except Exception as e:
        print("AI: Error:", e)


# ---------- OPEN APP ----------
def open_app(app_name):

    common_apps = {
        "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "paint": "mspaint.exe",
        "cmd": "cmd.exe",
        "wordpad": "write.exe"
    }

    if app_name in common_apps:
        try:
            subprocess.Popen(common_apps[app_name])
            print(f"AI: Opening {app_name}")
        except:
            print("AI: Couldn't open app.")
    else:
        print("AI: App not recognized.")


# ---------- CHATBOT ----------
while True:

    command = input("\nYou: ").strip()

    lower = command.lower()

    # Exit
    if lower == "exit":
        print("AI: Goodbye!")
        break

    # Time
    elif "time" in lower:
        now = datetime.datetime.now()
        print("AI:", now.strftime("%H:%M:%S"))

    # Date
    elif "date" in lower:
        today = datetime.datetime.now()
        print("AI:", today.strftime("%d-%m-%Y"))

    # Google Search
    elif lower.startswith("search "):
        query = command[7:]
        webbrowser.open(
            f"https://www.google.com/search?q={query}"
        )
        print("AI: Searching Google...")

    # Open App
    elif lower.startswith("open app "):
        app = lower.replace("open app ", "")
        open_app(app)

    # Find File
    elif lower.startswith("find "):

        target = command[5:]

        print("AI: Searching entire computer...")
        results = find_file(target)

        if results:

            print("\nFound Results:\n")

            for i, path in enumerate(results, start=1):
                print(f"{i}. {path}")

            choice = input(
                "\nEnter file number to open (or press Enter): "
            )

            if choice.isdigit():

                num = int(choice)

                if 1 <= num <= len(results):
                    open_file(results[num - 1])

        else:
            print("AI: No matching file found.")

    # Open Folder
    elif lower.startswith("open folder "):

        path = command.replace("open folder ", "")

        if os.path.exists(path):
            os.startfile(path)
            print("AI: Folder opened.")
        else:
            print("AI: Folder not found.")

    # Basic Chat
    elif "hello" in lower:
        print("AI: Hello!")

    elif "how are you" in lower:
        print("AI: I'm fine.")

    elif "your name" in lower:
        print("AI: I'm Flux AI.")

    elif "thank" in lower:
        print("AI: You're welcome.")

    else:
        print(
            "AI: I don't understand that command."
        )