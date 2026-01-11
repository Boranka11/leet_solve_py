from telethon.sync import TelegramClient, events
from telethon.sessions import StringSession
import re

# ==== Настройки ====
app_id = 22518922  # твой API ID
app_hash = "501d487f1a711a5c6b719b79b9eaa925"  # твой API hash
session = "12202540395.session"  # имя или путь к файлу сессии

# Создание клиента
client = TelegramClient(session, app_id, app_hash)

# ==== Обработчик сообщений ====
@client.on(events.NewMessage(from_users=777000))  # слушаем сообщения от Telegram
async def handle_income(event):
    # Исправлено регулярное выражение (была пропущена фигурная скобка)
    otp = re.search(r'\b(\d{5})\b', event.raw_text)
    if otp:
        print("Your code:", otp.group(1))  # показываем найденный код

print("Waiting for messages...")

# ==== Запуск клиента ====
with client:
    client.run_until_disconnected()
