# cloud_main.py
import os
import requests
import time

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
BIRDEYE_API_KEY = os.getenv("BIRDEYE_API_KEY")

def send_alert(msg: str):
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

def check_whales():
    url = "https://public-api.birdeye.so/defi/txs/v1?chain=solana&limit=50"
    headers = {"X-API-KEY": BIRDEYE_API_KEY}
    r = requests.get(url, headers=headers)
    data = r.json().get("data", {}).get("items", [])
    for tx in data:
        amount = tx.get("volumeUsd", 0)
        if amount > 500 * 170:
            send_alert(f"🐋 Whale transaction detected: {amount:.2f}$")
            time.sleep(1)

if name == "__main__":
    send_alert("🚀 SolMemeHunterPro Cloud Bot is running.")
    while True:
        check_whales()
        time.sleep(60)
