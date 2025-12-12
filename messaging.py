from telegram import Update, Message, InlineKeyboardMarkup,InlineKeyboardButton
from telegram.ext import ContextTypes
import users

def checking(txt:str, id:int):
    realTxt= txt.lower()
    slido = users.usersDict[id].slide
    listo = realTxt.split(".")

    if slido.lesion in listo and slido.organ not in listo and slido.stain not in listo:
        
        return "you only got the lesion right :/"
    elif slido.lesion not in listo and slido.organ in listo and slido.stain not in listo:
        return "you only got the organ right :/"

    elif slido.lesion not in listo and slido.organ not in listo and slido.stain in listo:
        return "you only got the stain right :/"

    elif slido.lesion in listo and slido.organ in listo and slido.stain not in listo:
        return "you got the stain  wrong -_-"
    elif slido.lesion not in listo and slido.organ in listo and slido.stain  in listo:
        return "you got the lesion wrong -_-"

    elif slido.lesion in listo and slido.organ not  in listo and slido.stain  in listo:
        return "you got the organ wrong -_-"

    elif slido.lesion not in listo and slido.organ not in listo and slido.stain not in listo:
        return "you got everything wrong XD"

    elif slido.lesion in listo and slido.organ in listo and slido.stain  in listo:
        return "you got everything right :3"


async def messaging(update:Update,context:ContextTypes.DEFAULT_TYPE):
    text= update.message.text

    print(update.effective_user.full_name + ':' +text)
    rep = checking(text, update.effective_user.id)
    await update.message.reply_text(rep+ "\n click the next buttom under the slide to show the answer :3")

