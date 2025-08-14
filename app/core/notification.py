import telegram
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Dict
import logging

class NotificationService:
    def __init__(self, telegram_bot_token: str, telegram_chat_id: str):
        self.bot_token = telegram_bot_token
        self.chat_id = telegram_chat_id
        self.bot = telegram.Bot(token=telegram_bot_token)
        
    async def send_telegram_message(self, message: str):
        """Отправка сообщения в Telegram"""
        try:
            await self.bot.send_message(chat_id=self.chat_id, text=message)
        except Exception as e:
            logging.error(f"Ошибка отправки Telegram: {e}")
            
    def send_email(self, subject: str, message: str, to_email: str):
        """Отправка email"""
        try:
            msg = MIMEMultipart()
            msg['From'] = "news@signal.engine"
            msg['To'] = to_email
            msg['Subject'] = subject
            msg.attach(MIMEText(message, 'html'))
            
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login("your_email@gmail.com", "password")
            server.send_message(msg)
            server.quit()
        except Exception as e:
            logging.error(f"Ошибка отправки email: {e}")