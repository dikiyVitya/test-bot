from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Токен бота (получи у @BotFather)
BOT_TOKEN = "8455736716:AAEI0fkUJSWfjFgdRZzmS9c-ist_j5jvcUk"

# Команда /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Создаем кнопки
    keyboard = [
        ["эрдни пидор?", "Кнопка 2"],
        ["Помощь"]
    ]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    
    await update.message.reply_text(
        "Привет! Я тестовый бот!",
        reply_markup=reply_markup
    )

# Обработка нажатий кнопок
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    
    if text == "эрдни пидор?":
        await update.message.reply_text("дааа!")
    elif text == "Кнопка 2":
        await update.message.reply_text("Ты нажал Кнопку 2!")
    elif text == "Помощь":
        await update.message.reply_text("Это помощь!")
    else:
        await update.message.reply_text("Не понимаю команду")

# Основная функция
def main():
    app = Application.builder().token(BOT_TOKEN).build()
    
    # Обработчики команд
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Запуск бота
    print("Бот запущен!")
    app.run_polling()

if __name__ == "__main__":
    main()