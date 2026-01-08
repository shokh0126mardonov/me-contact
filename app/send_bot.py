import os

from telegram.ext import Updater,CallbackContext,MessageHandler,Filters
from telegram import Update
from dotenv import load_dotenv

load_dotenv()

def send_bot_message(update:Update,context:CallbackContext):

    update.message.reply_text(
    f"👋 Assalomu alaykum, {update.effective_user.full_name}!\n\n"
    "📨 Xabaringizni oldim, rahmat!\n"
    "⏳ Tez orada siz bilan aloqaga chiqaman.\n"
    "🌟 Yaxshi kayfiyat tilayman!"
    )

    user = update.effective_user

    text = (
    "<b>📩 Yangi xabar!</b>\n\n"
    f"<b>👤 Ism:</b> {user.full_name}\n"
    f"<b>👤 Username:</b> @{user.username or 'yo‘q'}\n"
    f"<b>🆔 ID:</b> {user.id}\n"
    f"<b>💬 Xabar:</b> {update.message.text}"
    )

    context.bot.send_message(
    chat_id=os.getenv('ADMIN_CHAT_ID'),
    text=text,
    parse_mode="HTML"
    )


def main():
    updater = Updater(os.getenv('TOKEN'))

    dispatcher = updater.dispatcher
    dispatcher.add_handler(MessageHandler(Filters.text & ~Filters.command, send_bot_message))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()