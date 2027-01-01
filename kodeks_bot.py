import os, re, json, subprocess, telebot
from telebot import types
F=os.path.expanduser("~/.bot_token")
if not os.path.exists(F): open(F,"w").write(input("Bot tokeni: ").strip())
bot=telebot.TeleBot(open(F).read())
URL="https://efudbolbayniyazoc-code.github.io/kodeks/?v=5&bot="+bot.get_me().username
@bot.message_handler(commands=["start"])
def start(m):
    a=re.fullmatch(r"/start (k\d+)_([\d-]+)",m.text)
    if not a:
        kb=types.InlineKeyboardMarkup()
        kb.add(types.InlineKeyboardButton("Kodekslar",web_app=types.WebAppInfo(URL)),types.InlineKeyboardButton("Nizomlar",web_app=types.WebAppInfo(URL.split("?")[0]+"nizomlar.html?v=102")))
        return bot.send_message(m.chat.id,"Bo'limni tanlang:",reply_markup=kb)
    for n,nom,text in json.load(open(a[1]+".json")):
        if n==a[2]:
            bot.send_message(m.chat.id,"Audio tayyorlanmoqda...")
            open("t.txt","w").write(n+"-modda. "+nom+"\n"+text)
            subprocess.run(["edge-tts","--voice","uz-UZ-MadinaNeural","--file","t.txt","--write-media","a.mp3"],check=True)
            bot.send_audio(m.chat.id,open("a.mp3","rb"),title=n+"-modda")
@bot.callback_query_handler(func=lambda c:c.data=="nizomlar")
def nizomlar(c):
    bot.answer_callback_query(c.id)
    kb=types.InlineKeyboardMarkup()
    if os.path.exists("nizomlar.txt"):
        for q in open("nizomlar.txt",encoding="utf-8"):
            if "|" in q:
                nom,url=q.rsplit("|",1)
                if url.strip().startswith("https://"):
                    kb.add(types.InlineKeyboardButton(nom.strip(),url=url.strip()))
    matn="Nizomni tanlang:" if kb.keyboard else "Nizomlar bo'limi tez orada ochiladi."
    bot.send_message(c.message.chat.id,matn,reply_markup=kb)
bot.infinity_polling()
