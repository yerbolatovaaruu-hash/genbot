import os
import requests
from flask import Flask, request

app = Flask(__name__)

TOKEN = os.environ.get("BOT_TOKEN")
API = f"https://api.telegram.org/bot{TOKEN}"


keyboard = {
    "keyboard": [
        [{"text": "🧬 Генетика туралы"}],
        [{"text": "🔬 ДНҚ және РНҚ"}],
        [{"text": "🧪 Ген және хромосома"}],
        [{"text": "📊 Мендель заңдары"}],
        [{"text": "📝 Тест тапсыру"}],
        [{"text": "💡 Қызықты фактілер"}]
    ],
    "resize_keyboard": True
}

def send_message(chat_id, text):
    requests.post(
        API + "/sendMessage",
        json={
            "chat_id": chat_id,
            "text": text,
            "reply_markup": keyboard
        },
        timeout=15
    )

@app.route("/")
def home():
    return "GenBot is running! 🧬"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json(silent=True) or {}
    message = data.get("message", {})
    chat = message.get("chat", {})
    chat_id = chat.get("id")
    text = message.get("text", "")

    if not chat_id:
        return "OK"

    if text == "/start":
        answer = (
            "Сәлем! 🧬 GenBot-қа қош келдің!\n\n"
            "Генетика әлемін бірге үйренейік!\n"
            "Төмендегі мәзірден бөлім таңда."
        )
    elif text == "🧬 Генетика туралы":
        answer = (
            "Генетика — тұқым қуалаушылық "
            "пен өзгергіштікті зерттейтін ғылым."
        )
    elif text == "🔬 ДНҚ және РНҚ":
        answer = (
            "ДНҚ тұқым қуалайтын ақпаратты сақтайды.\n"
            "РНҚ генетикалық ақпараттың жүзеге асуына қатысады."
        )
    elif text == "🧪 Ген және хромосома":
        answer = (
            "Ген — ДНҚ-ның белгілі бір функционалдық бөлігі.\n"
            "Хромосома ДНҚ мен ақуыздардан тұрады."
        )
    elif text == "📊 Мендель заңдары":
        answer = (
            "Мендельдің негізгі заңдары:\n"
            "1. Біркелкілік заңы.\n"
            "2. Ажырау заңы.\n"
            "3. Тәуелсіз тұқым қуалау заңы."
        )
    elif text == "📝 Тест тапсыру":
        answer = (
            "Тест сұрағы:\n\n"
            "Тұқым қуалаушылықтың негізгі бірлігі?\n\n"
            "А) Жасуша\n"
            "В) Ген\n"
            "С) Ұлпа\n\n"
            "Жауабыңды А, В немесе С деп жаз."
        )
    elif text.upper() in ["А", "В", "С", "A", "B", "C"]:
        if text.upper() in ["В", "B"]:
            answer = "✅ Дұрыс! Жауабы — Ген."
        else:
            answer = "❌ Қате. Дұрыс жауап — В) Ген."
    elif text == "💡 Қызықты фактілер":
        answer = (
            "💡 Қызықты фактілер:\n"
            "1. Адамның дене жасушасында 46 хромосома бар.\n"
            "2. ДНҚ қос шиыршықты құрылымға ие.\n"
            "3. ДНҚ құрамында төрт негізгі азотты негіз бар."
        )
    else:
        answer = "Мәзірден қажетті бөлімді таңдаңыз 👇"

    send_message(chat_id, answer)
    return "OK"

if __name__ == "__main__":
    if TOKEN and os.environ.get("RENDER_EXTERNAL_URL"):
        requests.post(
            API + "/setWebhook",
            json={"url": os.environ.get("RENDER_EXTERNAL_URL") + "/webhook"},
            timeout=15
        )
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
    
