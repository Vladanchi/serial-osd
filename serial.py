import time
import datetime
import config
import telebot

TELEGRAM_TOKEN = config.TELEGRAM_TOKEN
if not TELEGRAM_TOKEN:
    raise ValueError("Ошибка токенов в config файле!")

bot = telebot.TeleBot(TELEGRAM_TOKEN)

@bot.message_handler(commands=["start"])
def start(m, res=False):
    bot.send_message(m.chat.id, f'Ваш id = {m.chat.id}')
    bot.send_message(m.chat.id, 'Сколько серий посмотрели?')

# Получение сообщений от юзера
@bot.message_handler(content_types=["text"])
def handle_text(message):
    try: count = int(message.text)
    except ValueError: 
        bot.send_message(message.chat.id, 'Введи число!')
        return  
    
    now = datetime.datetime.now()
    days = (datetime.date(2025,11,26)) - (datetime.date(2025
                                                        , int(now.month)
                                                        , int(now.day)))
    ostat = (34 - count) / days.days
    
    bot.send_message(message.chat.id, 'Чтобы успеть до 26 ноября, нужно смотреть каждый день по ... ')
    time.sleep(3)
    bot.send_message(message.chat.id, f"{round(ostat, 1)}")

# Запускаем бота
if __name__ == "__main__":
    print("Бот запущен!")
    
    bot.send_message(chat_id=794966312, text="Сколько серий посмотрели?")
    bot.polling(none_stop=True, interval=0)

""" 
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    reply_markup = ReplyKeyboardRemove()
    await update.message.reply_text(
        f"Сколько серий уже посмотрели?",
        reply_markup=reply_markup,
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print(update.message.chat_id)
    try: message = int(update.message.text)
    except ValueError: 
        await update.message.reply_text(
        f"Введи число!",
        reply_markup=ReplyKeyboardRemove(),)
        return  
    
    keyboard = [
        ["/start"],
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_text(
        f"Чтобы успеть до 26 ноября, нужно смотреть каждый день по ...",
        reply_markup=ReplyKeyboardRemove(),
    )
    time.sleep(3)
    now = datetime.datetime.now()
    days = (datetime.date(2025,11,26)) - (datetime.date(2025, int(now.month), int(now.day)))
    ostat = (34 - message) / days.days
    await update.message.reply_text(
        f"{round(ostat, 1)} серий!",
        reply_markup=reply_markup,
    )

if __name__ == "__main__":
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    Update.effective_chat = 794966312
    Update.message.send_message("Сколько серий посмотрели?")

    print("Бот запущен!")
    app.run_polling()
 """