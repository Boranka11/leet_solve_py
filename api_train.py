import requests
import telebot
from telebot import types
from bs4 import BeautifulSoup
def get_currency_rate(currency_code="USD"):
    url="https://www.cbr.ru/scripts/XML_daily.asp"
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'xml')
    currency = soup.find('CharCode', text=currency_code).find_parent('Valute')
    if currency:
        value = currency.Value.text.replace('.','.')
        name= currency.Name.text
        return f"{currency_code} ({name}): {value} rub"
    else:
        return "not found"


def get_weather(city="Varna"):
    api_key = "e7beab77cc77d0fa3e64e7a4c3464850"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric&lang=ru"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        temperature = data['main']['temp']
        description = data['weather'][0]['description']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        weather_report = (
            f"Погода в {city}:\n"
            f"🌡 Температура: {temperature}°C\n"
            f"☁️ Состояние: {description}\n"
            f"💧 Влажность: {humidity}%\n"
            f"🌬 Ветер: {wind_speed} м/с"
        )
        return weather_report
    except requests.exceptions.RequestException as e:
        return f"Ошибка при получении погоды: {e}"
    except KeyError:
        return "Не удалось обработать данные о погоде"

bot = telebot.TeleBot("7996491368:AAFMGSAqZUwpYkPHUeLJ6Pfmyg73W-SLpzk")
@bot.message_handler(commands=['start'])
def welcome(message):
    bot.reply_to(message, "Hi")
@bot.message_handler(commands=['usd'])
def course(message):
    bot.reply_to(message, get_currency_rate("USD"))
@bot.message_handler(commands=['eur'])
def eur(message):
    bot.reply_to(message,get_currency_rate("EUR"))
@bot.message_handler(commands=['weather'])
def weather_com(message):
   weather_report = get_weather()
   bot.reply_to(message, weather_report)
bot.polling()