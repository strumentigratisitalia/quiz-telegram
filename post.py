import json, os, urllib.request, urllib.parse

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT = "@QuizConcorsiOgniGiorno"
PROMO = ("Anteprima gratuita degli schemi sulla Legge 241 (4 pagine + quiz):\n"
         "https://strumentiitalia.gumroad.com/l/legge-241-anteprima\n\n"
         "Versione completa con tabelle e 60 quiz con soluzioni:\n"
         "https://strumentiitalia.gumroad.com/l/legge-241-schemi")

def call(method, data):
    body = urllib.parse.urlencode(data).encode()
    with urllib.request.urlopen(f"https://api.telegram.org/bot{TOKEN}/{method}", body, timeout=30) as r:
        res = json.load(r)
    if not res.get("ok"):
        raise SystemExit(f"{method} fallito: {res}")
    return res["result"]

quiz = json.load(open("quiz.json", encoding="utf-8"))
stato = json.load(open("stato.json", encoding="utf-8"))
i = stato["prossimo"] % len(quiz)
q = quiz[i]
call("sendPoll", {
    "chat_id": CHAT, "question": q["q"], "options": json.dumps(q["o"], ensure_ascii=False),
    "type": "quiz", "is_anonymous": "true", "correct_option_id": q["c"], "explanation": q["e"],
})
stato["prossimo"] = i + 1
stato["pubblicati"] = stato.get("pubblicati", 0) + 1
if stato["pubblicati"] % 5 == 0:
    call("sendMessage", {"chat_id": CHAT, "text": PROMO, "disable_web_page_preview": "false"})
json.dump(stato, open("stato.json", "w", encoding="utf-8"))
print("pubblicato quiz", i)
