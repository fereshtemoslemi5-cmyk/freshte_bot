import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton
import json
import staypresent

TOKEN = "9190827169:AAGcYrcvYb9OyKSE-_QsHdCSb-bNLqVhXcM"
bot = telebot.TeleBot(TOKEN)

FILE_NAME = "sefareshat.json"
hafezeye_robat = {} 

def save_order(user_id, esm, sefaresh):
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        data = []

    data.append({"user_id": user_id, "esm": esm, "sefaresh": sefaresh})

    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = KeyboardButton("منوی شیرینی‌ها")
    btn2 = KeyboardButton("سفارش جدید")
    markup.add(btn1, btn2)
    
    bot.reply_to(message, "سلام! به قنادی فرشته خوش آمدید. چه کاری براتون انجام بدم؟", reply_markup=markup)

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    user_id = message.from_user.id
    matn = message.text

    if matn == "منوی شیرینی‌ها":
        bot.reply_to(message, "🍰 منوی ما:\n\n۱. شیرینی نخودچی (۱ کیلو = ۲۰۰,۰۰۰ تومان)\n۲. کیک شکلاتی (۱ کیلو = ۳۵۰,۰۰۰ تومان)\n۳. باقلوا (۱ کیلو = ۴۵۰,۰۰۰ تومان)\n\nبرای سفارش، روی دکمه 'سفارش جدید' بزنید.")
        
    elif matn == "سفارش جدید":
        hafezeye_robat[user_id] = {"step": "waiting_name", "esm": None}
        bot.reply_to(message, "📝 لطفاً اسم خودتون رو وارد کنید:")
        
    elif hafezeye_robat.get(user_id, {}).get("step") == "waiting_name":
        hafezeye_robat[user_id]["esm"] = matn
        hafezeye_robat[user_id]["step"] = "waiting_order"
        bot.reply_to(message, f"ممنون {matn}! حالا لطفاً سفارش خودتون رو وارد کنید:")
        
    elif hafezeye_robat.get(user_id, {}).get("step") == "waiting_order":
        esm = hafezeye_robat[user_id]["esm"]
        sefaresh = matn
        
        save_order(user_id, esm, sefaresh)
        
        bot.reply_to(message, f"✅ سفارش شما ثبت شد!\n\n👤 نام: {esm}\n🍰 سفارش: {sefaresh}\n\nبا تشکر از خرید شما!")
        
        hafezeye_robat[user_id] = {}
        
    else:
        bot.reply_to(message, "لطفاً یکی از دکمه‌های پایین رو انتخاب کنید.")

print("Robat roshan shod!")
# Inja be jaye polling, az staypresent estefade mikonim ta Render error nade
staypresent.run("bot.py", port=8080)
