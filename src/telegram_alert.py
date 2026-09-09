"""
Manages sending text and photo notifications via the Telegram Bot API.
"""
import requests
import os

class TelegramNotifier:
    def __init__(self, bot_token, chat_id):
        self.bot_token = bot_token
        self.chat_id = chat_id
        self.base_url = f"https://api.telegram.org/bot{self.bot_token}"

    def send_message(self, message):
        """Sends a simple text alert to the Telegram group/user."""
        url = f"{self.base_url}/sendMessage"
        payload = {"chat_id": self.chat_id, "text": message}
        try:
            requests.post(url, data=payload)
        except Exception as e:
            print(f"[ERROR] Failed to send Telegram message: {e}")

    def send_photo(self, image_path, caption=""):
        """Sends an image (evidence of detection) with an alert caption."""
        if not os.path.exists(image_path):
            print("[ERROR] Alert image not found.")
            return

        url = f"{self.base_url}/sendPhoto"
        payload = {"chat_id": self.chat_id, "caption": caption}
        try:
            with open(image_path, 'rb') as photo:
                requests.post(url, data=payload, files={"photo": photo})
        except Exception as e:
            print(f"[ERROR] Failed to send Telegram photo: {e}")