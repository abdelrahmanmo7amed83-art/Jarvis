from flask import Flask, render_template, request, jsonify, session
from groq import Groq
import os

app = Flask(__name__)
app.secret_key = "supersecretkey"

client = Groq(api_key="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")

MODEL = "llama-3.3-70b-versatile"


# simple memory per session
def get_memory():
    if "memory" not in session:
        session["memory"] = []
    return session["memory"]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]

    memory = get_memory()
    memory.append({"role": "user", "content": user_message})

    messages = [
        {"role": "system", "content": "You are Jarvis, a smart AI assistant. Be short, helpful, and friendly."}
    ] + memory[-10:]  # last 10 messages

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages
    )

    reply = response.choices[0].message.content

    memory.append({"role": "assistant", "content": reply})
    session["memory"] = memory

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)