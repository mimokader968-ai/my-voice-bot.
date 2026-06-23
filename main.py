import telebot
import os

# التوكن ديال البوت ديالك
BOT_TOKEN = "8836511540:AAH2hGtIXqkZsXHrf3xrGWf13FhS7opZPuY"

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, "البوت شغال الآن من GitHub!")

bot.infinity_polling()
