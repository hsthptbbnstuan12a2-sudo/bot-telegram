from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, MessageHandler, Filters, CallbackContext, CommandHandler, CallbackQueryHandler
from googletrans import Translator
from pypinyin import lazy_pinyin

TOKEN = "8754797161:AAGZvFPaxF_WJRYDJCmxQ0PW5jsvPe-l4K0"

translator = Translator()

# Hàm kiểm tra tiếng Trung
def is_chinese(text):
    for ch in text:
        if '\u4e00' <= ch <= '\u9fff':
            return True
    return False

# Dịch tự động
def translate_text(update: Update, context: CallbackContext):
    text = update.message.text

    if is_chinese(text):
        result = translator.translate(text, dest='vi')
        translated = result.text
        lang = "zh"
    else:
        result = translator.translate(text, dest='zh-cn')
        translated = result.text
        lang = "vi"

    keyboard = [
        [InlineKeyboardButton("📖 Pinyin", callback_data=f"pinyin|{text}")]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    update.message.reply_text(f"🔄 Dịch:\n{translated}", reply_markup=reply_markup)

# Lệnh /p để hiện pinyin
def pinyin_command(update: Update, context: CallbackContext):
    text = " ".join(context.args)

    if not text:
        update.message.reply_text("❗ Dùng: /p 你好")
        return

    py = " ".join(lazy_pinyin(text))
    update.message.reply_text(f"📖 Pinyin:\n{py}")

# Nút bấm pinyin
def button(update: Update, context: CallbackContext):
    query = update.callback_query
    query.answer()

    data = query.data.split("|")

    if data[0] == "pinyin":
        text = data[1]
        py = " ".join(lazy_pinyin(text))
        query.message.reply_text(f"📖 Pinyin:\n{py}")

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, translate_text))
    dp.add_handler(CommandHandler("p", pinyin_command))
    dp.add_handler(CallbackQueryHandler(button))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()