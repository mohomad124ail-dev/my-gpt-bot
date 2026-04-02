import telebot
from g4f.client import Client

# التوكن الخاص بك
TOKEN = '8615035648:AAF_o8ppL6DWU1y-o0dBDG27pjJ8UGEyNDI'

# تهيئة البوت والذكاء الاصطناعي
bot = telebot.TeleBot(TOKEN)
client = Client()

# ذاكرة المحادثة لكل مستخدم
user_history = {}

@bot.message_handler(func=lambda m: True)
def chat(m):
    user_id = m.chat.id
    user_text = m.text

    # إنشاء سجل محادثة جديد إذا كان المستخدم يراسل البوت لأول مرة
    if user_id not in user_history:
        user_history[user_id] = [
            {"role": "system", "content": "أنت مساعد ذكي جداً، تجيب بذكاء وتستخدم اللهجة العراقية أحياناً."}
        ]

    # إضافة رسالة المستخدم للذاكرة
    user_history[user_id].append({"role": "user", "content": user_text})

    try:
        # إظهار حالة "يكتب الآن..." في التلغرام
        bot.send_chat_action(user_id, 'typing')

        # طلب الرد من الذكاء الاصطناعي مع إرسال التاريخ
        response = client.chat.completions.create(
            model="gpt-4",
            messages=user_history[user_id]
        )

        reply = response.choices[0].message.content

        # إضافة الرد للذاكرة
        user_history[user_id].append({"role": "assistant", "content": reply})

        # إرسال الرد للمستخدم
        bot.reply_to(m, reply)

        # تنظيف الذاكرة إذا أصبحت طويلة جداً (أكثر من 15 رسالة)
        if len(user_history[user_id]) > 15:
            user_history[user_id].pop(1)

    except Exception as e:
        print(f"Error: {e}")
        bot.reply_to(m, "تعذّر الرد حالياً، حاول مرة أخرى!")

print("البوت شغال الآن على السيرفر...")
bot.polling()
