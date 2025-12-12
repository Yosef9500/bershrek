from telegram import Update, InlineKeyboardButton,InlineKeyboardMarkup
from telegram.ext import (ContextTypes,Application,
                          CommandHandler, CallbackQueryHandler
                          ,MessageHandler, filters)
from quering import quing
from messaging import messaging
from users import Userr
import users
from slides import secs


TOKEN = '8339776061:AAHa7Aj15QC1v5uz8zTLRiCFvq2GtQP44Yk'


async def start(update:Update, context:ContextTypes.DEFAULT_TYPE):
    theUser = update.effective_user
    you = Userr(theUser.first_name,
                theUser.last_name,
                theUser.username,
                theUser.id,
                [],[x for x in secs],[],None)
    users.usersDict[theUser.id] = you

    await update.message.reply_text(
            text=f"Hallo Boss!!\nselect the sections you wish to practice from below\n\nsections selected: {you.selected}",
            reply_markup=InlineKeyboardMarkup(
                [[InlineKeyboardButton(text=x, callback_data=x)] for x in you.unselected] + [[
                    InlineKeyboardButton(text="ALL!!!",
                                         callback_data="ALL")
                ]]))



def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start",start))
    app.add_handler(CallbackQueryHandler(quing))
    app.add_handler(MessageHandler(filters.TEXT, messaging))
    app.run_polling()


if __name__ == '__main__':
    main()
