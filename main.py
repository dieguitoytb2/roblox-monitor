import requests
import time
import os
from flask import Flask
from threading import Thread

UNIVERSE_ID = 10267970832  # <-- TROCA pelo teu Universe ID
WEBHOOK_URL = os.getenv("https://discordapp.com/api/webhooks/1515573682636849162/baqe-gmW2LY4D_6MrHCtfkz0If3Eah2-KLLl_t60SP5Vaiyi4K1iDAT4ksQKcBfi4MnZ")
CHECK_INTERVAL = 300
ALERT_UP = 10
ALERT_DOWN = 0

app = Flask('')

@app.route('/')
def home():
    return "Bot vivo 💛"

def run_web():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

def send_discord(msg, color=3447003):
    try:
        requests.post(WEBHOOK_URL, json={
            "embeds": [{"title": "📊 Roblox Monitor", "description": msg, "color": color}]
        }, timeout=10)
    except Exception as e:
        print(f"Erro webhook: {e}")

def get_game_info():
    url = f"https://games.roblox.com/v1/games?universeIds={UNIVERSE_ID}"
    r = requests.get(url, timeout=10)
    d = r.json()["data"][0]
    return d["name"], d["playing"], d["visits"]

def monitor():
    last = None
    send_discord("🟢 Bot iniciado!", color=5763719)
    while True:
        try:
            name, playing, visits = get_game_info()
            print(f"[{time.strftime('%H:%M:%S')}] {name}: {playing}")
            if last is not None:
                if last < ALERT_UP <= playing:
                    send_discord(f"🔥 **{name}** bombando!\n👥 **{playing}** jogadores\n📈 {visits:,} visitas", color=15844367)
                elif last > ALERT_DOWN and playing == ALERT_DOWN:
                    send_discord(f"💤 **{name}** ficou vazio.\nÚltimo pico: {last}", color=10038562)
            last = playing
        except Exception as e:
            print(f"Erro: {e}")
        time.sleep(CHECK_INTERVAL)

Thread(target=run_web).start()
monitor()
