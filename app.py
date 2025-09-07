from flask import Flask, render_template, request, jsonify
from chatbot import Chatbot

app = Flask(__name__)
bot = Chatbot()

@app.route("/")
def home():
    return render_template("index.html")

@app.post("/chat")
def chat():
    data = request.get_json(force=True, silent=True) or {}
    msg = data.get("message", "")
    reply = bot.respond(msg)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
