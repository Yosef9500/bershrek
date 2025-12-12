from telegram import (Update
                      ,InlineQuery
                      , InlineKeyboardButton
                      , InlineKeyboardMarkup)
import users 
from slides import secs
from telegram.ext import ContextTypes


def yeah(theQ:str, id):
    if theQ == "ALL":
        users.usersDict[id].selected = []
        users.usersDict[id].unselected = [ x for x in secs]
        for i in secs:
            users.usersDict[id].selected.append(i)
        for y in secs:
            
            users.usersDict[id].unselected.remove(y)
        
        newInline = [[InlineKeyboardButton(callback_data=x
                                           , text= x+"✅"
                                           )] for x in users.usersDict[id].selected] + [
         [InlineKeyboardButton(callback_data=x
                                           , text= x
                                           )] for x in users.usersDict[id].unselected] +[
         [InlineKeyboardButton(callback_data="ALL",
                               text="ALL!!!"),
          InlineKeyboardButton(callback_data="GO",
                               text="GO!!!!")]]
        
        newText = f"Now choose the sections you wanna practice :3\nsection selected:{" - ".join(users.usersDict[id].selected)}"
        return {"inline":newInline,
                "text":newText,
                "img":None}
        
         
    if theQ in secs and users.usersDict[id].selected.count(theQ) == 0:
        users.usersDict[id].selected.append(theQ)
        users.usersDict[id].unselected.remove(theQ)
        newInline = [[InlineKeyboardButton(callback_data=x
                                           , text= x+"✅"
                                           )] for x in users.usersDict[id].selected] + [
         [InlineKeyboardButton(callback_data=x
                                           , text= x
                                           )] for x in users.usersDict[id].unselected] +[
         [InlineKeyboardButton(callback_data="ALL",
                               text="ALL!!!"),
InlineKeyboardButton(callback_data="GO",
                               text="GO!!!!")]]

    
        newText = f"Now choose the sections you wanna practice :3\nsection selected:{" - ".join(users.usersDict[id].selected)}"
        return {"inline":newInline,
                "text":newText,
                "img":None}
        

    elif theQ in secs and users.usersDict[id].selected.count(theQ) != 0:
        users.usersDict[id].unselected.append(theQ)
        users.usersDict[id].selected.remove(theQ)
        newInline = [[InlineKeyboardButton(callback_data=x
                                           , text= x+"✅"
                                           )] for x in users.usersDict[id].selected] + [
         [InlineKeyboardButton(callback_data="ALL",
                               text="ALL!!!"),
InlineKeyboardButton(callback_data=x
                                           , text=x 
                                           )] for x in users.usersDict[id].unselected]

        
    
        newText = f"Now choose the sections you wanna practice :3\nsection selected:{" - ".join(users.usersDict[id].selected)}"
        return {"inline":newInline,
                "text":newText,
                "img":None}
    
    if theQ == "GO":
        users.usersDict[id].sliding()
        
        theSlide = users.usersDict[id].takingSlide()
        newInline=[[InlineKeyboardButton(text="Comment",callback_data="comment")]]
        newText = "what is this slide??"
        return{
                "inline":newInline,
                "newText":newInline,
                "img":theSlide
                }
    if theQ == "next":

        
        theSlide = users.usersDict[id].takingSlide()
        newInline=[[InlineKeyboardButton(text="Comment",callback_data="comment")]]
        newText = "what is this slide??"
            
        return{
                "inline":newInline,
                "newText":newInline,
                "img":theSlide
                }


async def quing(update:Update, context:ContextTypes.DEFAULT_TYPE):

    theSlide = users.usersDict[update.effective_user.id].slide
    q= update.callback_query
    yeahyeah = yeah(q.data, update.effective_user.id)
    print(update.effective_user.full_name + ':' + q.data)
    await q.answer()

    if theSlide != None or update.message != None:

        await q.edit_message_text(
                text=f"lesion: {theSlide.lesion}\norgan: {theSlide.organ}\nstain: {theSlide.stain}\n\ncomment:\n{theSlide.comment}")
    
    if yeahyeah["img"] != None:
        await update.effective_user.send_photo(yeahyeah["img"].path)
        await update.effective_user.send_message(
                text="What is this slide??\n\nanswer in the following formate plz :3\nlesion.organ.stain",
                reply_markup=InlineKeyboardMarkup(
                    [[
                    
                      InlineKeyboardButton(text="next",
                                           callback_data="next")]]))
    elif yeahyeah["img"] == None and q.data != "GO" and q.data !="ALL" and q.data not in secs:
        await update.effective_user.send_message("Congratssssssss!!!!\n\nstart new one? /start")
        
    else:
        
        await q.edit_message_text(text=yeahyeah["text"],
                              reply_markup=InlineKeyboardMarkup(yeahyeah["inline"]))
    


