import telebot
import os

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "مرحبًا 👋 أنا بوت تجريبي أعمل على Render!")

@bot.message_handler(func=lambda message: True)
def echo(message):
    bot.reply_to(message, f"قلت: {message.text}")

if __name__ == "__main__":
    print("✅ البوت يعمل الآن...")
    bot.polling(none_stop=True)
