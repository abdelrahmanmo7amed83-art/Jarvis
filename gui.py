import customtkinter as ctk
from assistant import Jarvis

jarvis = Jarvis()

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("1000x700")
app.title("Jarvis AI Assistant")

label = ctk.CTkLabel(app, text="Ask Jarvis anything!", font=("Arial", 24))
label.pack(pady=20)

box = ctk.CTkTextbox(app, width=800, height=400, font=("Arial", 14))
box.pack(pady=20)

entry = ctk.CTkEntry(app, width=600, font=("Arial", 14))
entry.pack(pady=10)

def run():
    cmd = entry.get()
    box.insert("end", f"You: {cmd}")
    result = jarvis.execute(cmd)
    box.insert("end", f"Jarvis: {result}")
    jarvis.speak(result)
    entry.delete(0, "end")

btn = ctk.CTkButton(app, text="Run", command=run)
btn.pack()

def voice():
    cmd = jarvis.listen()
    box.insert("end", f"You: {cmd}")

    result = jarvis.execute(cmd)

    box.insert("end", f"Jarvis: {result}")
    jarvis.speak(result)


btn2 = ctk.CTkButton(app, text="Voice", command=voice)
btn2.pack()

app.mainloop()