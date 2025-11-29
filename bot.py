import os
from dotenv import load_dotenv
import telebot
import yfinance as yf

load_dotenv()
KEY = os.getenv("API_KEY")

bot = telebot.TeleBot(KEY)






# SENDING MESSAGES 
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Welcome to the Stock Bot! Type stock <TICKER> to get stock information.")



# SOME INTERACTIVE CHATS
# ------------------------------

@bot.message_handler(func=lambda m: m.text and m.text.lower() in ["hi", "hello", "hey"])
def greet(message):
    bot.reply_to(message, "Hello! How can I assist you today?")

@bot.message_handler(func=lambda m: m.text and m.text.lower() == "how are you")
def how_are_you(message):
    bot.reply_to(message, "I'm just a bot, but I'm running smoothly!")




# GET STOCK INFOS 
@bot.message_handler(func=lambda m: bool(m.text) and m.text.lower().startswith("stock "))
def send_stock_info(message):
    try:
        parts = message.text.split()
        if len(parts) < 2:
            bot.reply_to(message, "Usage: stock <TICKER>")
            return

        ticker = parts[1].upper()
        stock = yf.Ticker(ticker)
        info = stock.info or {}

        response = (
            f"Stock: {info.get('shortName', 'N/A')}\n"
            f"Price: {info.get('regularMarketPrice', 'N/A')}\n"
            f"Change: {info.get('regularMarketChangePercent', 'N/A')}%"
        )
        bot.reply_to(message, response)

    except Exception as e:
        bot.reply_to(message, "Error retrieving stock information. Check the ticker.")


bot.polling()
