import speech_recognition as sr
import pyttsx3
import datetime
import random
import webbrowser
import wikipedia
import pyjokes
import requests
import math
import customtkinter as ctk
import threading
import subprocess
from tkinter import scrolledtext, Tk

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 150)
engine.setProperty('volume', 1.0)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source, phrase_time_limit=7)
    try:
        command = r.recognize_google(audio, language='en-in')
        print(f"You said: {command}")
        return command.lower()
    except Exception:
        speak("Sorry, I didn't get that. Please say again.")
        return "none"

# Extended commands dictionary with 50+ PC applications
commands_dict = {
    "calculator": "calc.exe",
    "notepad": "notepad.exe",
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "firefox": r"C:\Program Files\Mozilla Firefox\firefox.exe",
    "edge": r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "file explorer": "explorer",
    "command prompt": "cmd.exe",
    "paint": "mspaint.exe",
    "word": r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
    "excel": r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE",
    "powerpoint": r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE",
    "outlook": r"C:\Program Files\Microsoft Office\root\Office16\OUTLOOK.EXE",
    "onenote": r"C:\Program Files\Microsoft Office\root\Office16\ONENOTE.EXE",
    "vlc": r"C:\Program Files\VideoLAN\VLC\vlc.exe",
    "spotify": r"C:\Users\YourUserName\AppData\Roaming\Spotify\Spotify.exe",
    "task manager": "taskmgr.exe",
    "control panel": "control",
    "registry editor": "regedit",
    "device manager": "devmgmt.msc",
    "services": "services.msc",
    "event viewer": "eventvwr",
    "powershell": "powershell.exe",
    "snipping tool": "snippingtool",
    "magnify": "magnify",
    "wordpad": "write.exe",
    "media player": "wmplayer.exe",
    "paint 3d": "ms-paint:",
    "photos": "ms-photos:",
    "microsoft store": "ms-windows-store:",
    "settings": "ms-settings:",
    "windows security": "ms-settings:windowsdefender",
    "windows update": "ms-settings:windowsupdate",
    "visual studio code": r"C:\Users\YourUserName\AppData\Local\Programs\Microsoft VS Code\Code.exe",
    "notepad++": r"C:\Program Files\Notepad++\notepad++.exe",
    "adobe reader": r"C:\Program Files (x86)\Adobe\Acrobat Reader DC\Reader\AcroRd32.exe",
    "zoom": r"C:\Users\YourUserName\AppData\Roaming\Zoom\bin\Zoom.exe",
    "discord": r"C:\Users\YourUserName\AppData\Local\Discord\Update.exe --processStart Discord.exe",
    "steam": r"C:\Program Files (x86)\Steam\Steam.exe",
    "skype": r"C:\Program Files (x86)\Microsoft\Skype for Desktop\Skype.exe",
    "teamviewer": r"C:\Program Files (x86)\TeamViewer\TeamViewer.exe",
    "filezilla": r"C:\Program Files\FileZilla FTP Client\filezilla.exe",
    "putty": r"C:\Program Files\PuTTY\putty.exe",
    "git bash": r"C:\Program Files\Git\git-bash.exe",
    "sublime text": r"C:\Program Files\Sublime Text\sublime_text.exe",
    "winrar": r"C:\Program Files\WinRAR\WinRAR.exe",
    "7zip": r"C:\Program Files\7-Zip\7zFM.exe",
    "vmware": r"C:\Program Files (x86)\VMware\VMware Workstation\vmware.exe",
    "virtualbox": r"C:\Program Files\Oracle\VirtualBox\VirtualBox.exe",
    "brave": r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe",
    "opera": r"C:\Users\YourUserName\AppData\Local\Programs\Opera\opera.exe",
}

# Website shortcuts
websites = {
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "facebook": "https://www.facebook.com",
    "instagram": "https://www.instagram.com",
    "twitter": "https://www.twitter.com",
    "linkedin": "https://www.linkedin.com",
    "github": "https://www.github.com",
    "stackoverflow": "https://www.stackoverflow.com",
    "reddit": "https://www.reddit.com",
    "amazon": "https://www.amazon.in",
    "flipkart": "https://www.flipkart.com",
    "netflix": "https://www.netflix.com",
    "hotstar": "https://www.hotstar.com",
    "prime video": "https://www.primevideo.com",
    "whatsapp": "https://web.whatsapp.com",
    "gmail": "https://mail.google.com",
    "drive": "https://drive.google.com",
    "wikipedia": "https://www.wikipedia.org",
    "geeksforgeeks": "https://www.geeksforgeeks.org",
    "w3schools": "https://www.w3schools.com",
    "coursera": "https://www.coursera.org",
    "udemy": "https://www.udemy.com",
    "khan academy": "https://www.khanacademy.org",
}

# Weather API key (get free from openweathermap.org)
WEATHER_API_KEY = "AIzaSyBuL1zx-tqAZnw7FCd5LQHh_VSRSBYKZHo"

def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={AIzaSyBuL1zx-tqAZnw7FCd5LQHh_VSRSBYKZHo}&units=metric"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        temp = data['main']['temp']
        desc = data['weather'][0]['description']
        return f"Weather in {city}: {temp}°C, {desc}"
    else:
        return "Sorry, couldn't fetch weather data."

def process_command(command, chat_display):
    chat_display.config(state='normal')
    chat_display.insert('end', f"You: {command}\n")
    chat_display.config(state='disabled')
    chat_display.see('end')

    response = None

    # Check for PC applications
    for key in commands_dict:
        if key in command:
            response = f"Opening {key}"
            try:
                subprocess.Popen(commands_dict[key])
            except Exception as e:
                response = f"Failed to open {key}: {str(e)}"
            break

    # Check for website opening
    if response is None:
        for site in websites:
            if site in command and any(word in command for word in ["open", "go to", "visit"]):
                response = f"Opening {site}"
                webbrowser.open(websites[site])
                break

    # Time
    if response is None and "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        response = f"The current time is {current_time}"

    # Date
    if response is None and "date" in command:
        current_date = datetime.datetime.now().strftime("%B %d, %Y")
        response = f"Today's date is {current_date}"

    # Joke
    if response is None and "joke" in command:
        response = pyjokes.get_joke()

    # Weather
    if response is None and "weather" in command:
        city = command.replace("weather in", "").replace("weather", "").strip() or "New York"
        response = get_weather(city)

    # Math calculation (safe eval)
    if response is None and ("calculate" in command or "math" in command):
        try:
            expr = command.replace("calculate", "").replace("math", "").strip()
            # Safe eval with math module
            result = eval(expr, {"__builtins__": {}}, {"math": math, "random": random, "datetime": datetime})
            response = f"The result is {result}"
        except Exception:
            response = "Sorry, invalid calculation."

    # Search YouTube
    if response is None and "youtube" in command and "search" in command:
        query = command.replace("youtube", "").replace("search", "").strip()
        response = f"Searching YouTube for {query}"
        webbrowser.open(f"https://www.youtube.com/results?search_query={query}")

    # Search Wikipedia
    if response is None and ("wikipedia" in command or "who is" in command or "what is" in command):
        query = command.replace("wikipedia", "").replace("who is", "").replace("what is", "").strip()
        try:
            result = wikipedia.summary(query, sentences=2)
            response = f"According to Wikipedia: {result}"
        except Exception:
            response = "Sorry, I couldn't find that on Wikipedia."

    # Google search for anything else
    if response is None and ("search" in command or "google" in command or "find" in command):
        query = command.replace("search", "").replace("google", "").replace("find", "").replace("for", "").strip()
        response = f"Searching Google for {query}"
        webbrowser.open(f"https://www.google.com/search?q={query}")

    # Exit command
    if response is None and ("exit" in command or "quit" in command or "close" in command):
        response = "Closing assistant. Goodbye!"
        speak(response)
        chat_display.config(state='normal')
        chat_display.insert('end', f"Assistant: {response}\n")
        chat_display.config(state='disabled')
        chat_display.see('end')
        app.after(2000, app.destroy)  # Close after 2 seconds
        return

    # Default: Google search if nothing matches
    if response is None:
        response = f"Searching Google for {command}"
        webbrowser.open(f"https://www.google.com/search?q={command}")

    speak(response)
    chat_display.config(state='normal')
    chat_display.insert('end', f"Assistant: {response}\n\n")
    chat_display.config(state='disabled')
    chat_display.see('end')

def run_assistant(chat_display):
    speak("Voice assistant started. Please speak your command.")
    while True:
        query = take_command()
        if query != "none":
            process_command(query, chat_display)

# Modern CustomTkinter GUI Setup
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("800x600")
app.title("Ultimate Voice Assistant")

# Title
title = ctk.CTkLabel(app, text="🎤 Ultimate Voice Assistant", font=ctk.CTkFont(size=32, weight="bold"))
title.pack(pady=20)

# Subtitle
subtitle = ctk.CTkLabel(app, text="Advanced features: Apps, Web, Weather, Math, Jokes & More!", 
                        font=ctk.CTkFont(size=16), text_color="gray")
subtitle.pack(pady=5)

# Chat Frame
chat_frame = ctk.CTkFrame(app)
chat_frame.pack(pady=10, padx=20, fill='both', expand=True)

chat_display = scrolledtext.ScrolledText(chat_frame, font=("Arial", 12), bg="#2d2d2d", fg="white", wrap='word', state='disabled')
chat_display.pack(fill='both', expand=True)

# Status Label (optional, for future use)
status_var = ctk.StringVar(value="Click 'Start' to begin...")
status_label = ctk.CTkLabel(app, textvariable=status_var, font=ctk.CTkFont(size=14), wraplength=700)
status_label.pack(pady=10)

# Buttons Frame
buttons_frame = ctk.CTkFrame(app)
buttons_frame.pack(pady=10)

start_button = ctk.CTkButton(buttons_frame, text="🎙️ Start Listening", font=ctk.CTkFont(size=18, weight="bold"), 
                             command=lambda: threading.Thread(target=run_assistant, args=(chat_display,)).start(),
                             height=50, width=200, fg_color="#4CAF50", hover_color="#45a049")
start_button.grid(row=0, column=0, padx=10)

clear_button = ctk.CTkButton(buttons_frame, text="🗑️ Clear Chat", font=ctk.CTkFont(size=18, weight="bold"), 
                             command=lambda: [chat_display.config(state='normal'), chat_display.delete(1.0, 'end'), chat_display.config(state='disabled')],
                             height=50, width=200, fg_color="#FF9800", hover_color="#F57C00")
clear_button.grid(row=0, column=1, padx=10)

exit_button = ctk.CTkButton(buttons_frame, text="❌ Exit", font=ctk.CTkFont(size=18, weight="bold"), 
                            command=app.destroy, height=50, width=200,
                            fg_color="#f44336", hover_color="#da190b")
exit_button.grid(row=0, column=2, padx=10)

app.mainloop()