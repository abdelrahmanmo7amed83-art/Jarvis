from groq import Groq
import pyttsx3
import speech_recognition as sr
from config import GROQ_API_KEY, MODEL_NAME
import subprocess
import webbrowser
from automation import automate_task, automate_web_task, screenshot, rename_files, openWebApp
from memory import remember, recall

client = Groq(api_key=GROQ_API_KEY)

class Jarvis:

    def __init__(self):
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 170)

    def speak(self, text):
        print(f"Jarvis: {text}")
        self.engine.say(text)
        self.engine.runAndWait()

    def listen(self):
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Jarvis is listening...")
            audio = r.listen(source)
        try:
            command = r.recognize_google(audio)
            print(f"You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            self.speak("Sorry, I didn't catch that.")
            return ""
        except sr.RequestError:
            self.speak("Sorry, I'm having trouble connecting to the service.")
            return "";
        
    def ask_ai(self, prompt):
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }]
        )
        return response.choices[0].message.content
    
    def execute(self, command):
        if "automate" in command:
            task = command.replace("automate", "").strip()
            automate_task(task)
        elif "automate web" in command:
            task = command.replace("automate web", "").strip()
            automate_web_task(task)
        elif "screenshot" in command:
            screenshot("")
        elif "rename files in" in command:
            parts = command.split("in")
            folder = parts[1].strip()
            prefix = parts[0].replace("rename files", "").strip()
            rename_files(folder, prefix)
        elif "open" in command:
            webName = command.replace("open", "").strip()
            openWebApp(webName)
        elif "remember" in command:
            parts = command.split("remember")
            key_value = parts[1].strip().split("as")
            if len(key_value) == 2:
                key = key_value[0].strip()
                value = key_value[1].strip()
                remember(key, value)
                self.speak(f"Remembered {key} as {value}.")
            else:
                self.speak("Please provide a key and value in the format: remember [key] as [value].")
        elif "recall" in command:
            key = command.replace("recall", "").strip()
            value = recall(key)
            self.speak(f"{key} is {value}.")
        elif "ask ai" in command:
            prompt = command.replace("ask ai", "").strip()
            response = self.ask_ai(prompt)
            self.speak(response)
        elif "open chrome"  in command:
            webbrowser.open("https://www.google.com/chrome/")
        elif "google" in command:
            query = command.replace("google", "").strip()
            url = f"https://www.google.com/search?q={query}"
            webbrowser.open(url)
        elif "youtube" in command:
            query = command.replace("youtube", "").strip()
            url = f"https://www.youtube.com/results?search_query={query}"
            webbrowser.open(url)
        elif "open" in command:
            app_name = command.replace("open", "").strip()
            try:
                subprocess.Popen(app_name)
            except Exception as e:
                self.speak(f"Could not open {app_name}. Error: {str(e)}")
        elif "what do you remember about" in command:
            key = command.replace("what do you remember about", "").strip()
            value = recall(key)
            self.speak(f"{key} is {value}.")
        elif "what do you remeber" in command:
            key = command.replace("what do you remember", "").strip()
            value = recall(key)
            self.speak(f"{key} is {value}.")
        elif "rename files in" in command:
            parts = command.split("in")
            folder = parts[1].strip()
            prefix = parts[0].replace("rename files", "").strip()
            rename_files(folder, prefix)
        elif "exit" in command or "quit" in command:
            self.speak("Goodbye!")
            exit()
        else:
            self.speak("Command not recognized.")