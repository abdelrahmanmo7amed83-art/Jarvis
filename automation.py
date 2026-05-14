import os 
import webbrowser 
import pyautogui
import time

def google_search(query):
    url = f"https://www.google.com/search?q={query}"
    webbrowser.open(url)

def youtube_search(query):
    url = f"https://www.youtube.com/results?search_query={query}"
    webbrowser.open(url)

def open_application(app_name):
    if os.name == "nt":  # Windows
        os.startfile(app_name)
    elif os.name == "posix":  # macOS/Linux
        os.system(f"open {app_name}")
def automate_task(task):
    if "search google for" in task:
        query = task.replace("search google for", "").strip()
        google_search(query)
    elif "search youtube for" in task:
        query = task.replace("search youtube for", "").strip()
        youtube_search(query)
    elif "open" in task:
        app_name = task.replace("open", "").strip()
        open_application(app_name)
    else:
        print("Task not recognized.")

def screenshot(filename):
    if not os.path.exists("screenshots"):
        os.makedirs("screenshots")

    img = pyautogui.screenshot()
    path = f"screenshots/screen_{int(time.time())}.png"
    img.save(path)
    print(f"Screenshot saved to {path}")
    return path

def rename_files(folder, prefix):
    for i, filename in enumerate(os.listdir(folder)):
        ext = os.path.splitext(filename)[1]
        new_name = f"{prefix}_{i}{ext}"
        os.rename(os.path.join(folder, filename), os.path.join(folder, new_name))
    print(f"Files in {folder} renamed with prefix '{prefix}'")

def open_website(url):
    webbrowser.open(url)

def automate_web_task(task):
    if "open website" in task:
        url = task.replace("open website", "").strip()
        open_website(url)
    else:
        print("Web task not recognized.")

def openWebApp(webName):
    if webName == "gmail":
        webbrowser.open("https://mail.google.com")
    elif webName == "facebook":
        webbrowser.open("https://www.facebook.com")
    elif webName == "twitter":
        webbrowser.open("https://twitter.com")
    elif webName == "linkedin":
        webbrowser.open("https://www.linkedin.com")
    elif webName == "github":
        webbrowser.open("https://github.com")
    elif webName == "youtube":
        webbrowser.open("https://www.youtube.com")
    elif webName == "reddit":
        webbrowser.open("https://www.reddit.com")
    elif webName == "netflix":
        webbrowser.open("https://www.netflix.com")
    elif webName == "amazon":
        webbrowser.open("https://www.amazon.com")
    elif webName == "instagram":
        webbrowser.open("https://www.instagram.com")
    else:
        print(f"Web app '{webName}' not recognized.")

def open_file(file_path):
    if os.path.exists(file_path):
        os.startfile(file_path)
    else:
        print(f"File '{file_path}' not found.")
