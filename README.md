# Quiz concorsi su Telegram

Pubblica ogni giorno alle 7:43 e alle 18:43 (ora di Roma, d'inverno) un quiz da `quiz.json` sul canale https://t.me/QuizConcorsiOgniGiorno.
Ogni 5 quiz manda un messaggio con il link alle schede sulla Legge 241.

- `quiz.json`: domande `{"q", "o": [opzioni], "c": indice giusto, "e": spiegazione}`; per aggiungerne basta accodarle.
- `stato.json`: prossimo quiz da pubblicare (aggiornato dal workflow).
- Il token del bot sta nel secret `TELEGRAM_BOT_TOKEN`.
