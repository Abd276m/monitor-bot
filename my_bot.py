import time
import requests
from instagrapi import Client

# إعدادات حساب الانستغرام المراد مراقبته
BOT_USERNAME = "__z81.a"
BOT_PASSWORD = "Yasoo1988"
TARGET_USERNAME = "rooqiehh_12"

# إعدادات بوت تليجرام الخاص بك
TELEGRAM_BOT_TOKEN = "9189090069:AAGOEpFuf64WMZo9wVut8jbxy9O1G_1z5jE"
TELEGRAM_CHAT_ID = "5860305873"

def send_telegram_message(message):
    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
        payload = {
            "chat_id": TELEGRAM_CHAT_ID,
            "text": message
        }
        requests.post(url, json=payload)
    except Exception as e:
        print(f"خطأ في إرسال رسالة تليجرام: {e}")

print("[*] جاري تسجيل الدخول بحساب البوت على انستغرام...")
cl = Client()
cl.login(BOT_USERNAME, BOT_PASSWORD)

target_user_id = cl.user_id_from_username(TARGET_USERNAME)
print(f"[*] تم تسجيل الدخول بنجاح! يتم الآن مراقبة الحساب {TARGET_USERNAME}")

# حفظ البيانات الأولية للمقارنة لاحقاً
last_followers = set(cl.user_followers(target_user_id).keys())
last_following = set(cl.user_following(target_user_id).keys())
last_stories = cl.user_stories(target_user_id)
last_story_id = last_stories[0].id if last_stories else None

print("[*] بدأت عملية المراقبة بنجاح وتم ربط التليجرام...")
send_telegram_message("🤖 تم تشغيل بوت مراقبة انستغرام بنجاح، وستصلك التنبيهات هنا فوراً!")

while True:
    try:
        # مراقبة المتابعين الجدد
        current_followers = set(cl.user_followers(target_user_id).keys())
        new_followers = current_followers - last_followers
        if new_followers:
            for fid in new_followers:
                user_info = cl.user_info(fid)
                msg = f"🚨 تنبيه انستغرام: شخص جديد تابعها -> @{user_info.username}"
                print(f"[!] {msg}")
                send_telegram_message(msg)
            last_followers = current_followers

        # مراقبة من تقوم بمتابعتهم
        current_following = set(cl.user_following(target_user_id).keys())
        new_following = current_following - last_following
        if new_following:
            for fid in new_following:
                user_info = cl.user_info(fid)
                msg = f"🚨 تنبيه انستغرام: قامت بمتابعة شخص جديد -> @{user_info.username}"
                print(f"[!] {msg}")
                send_telegram_message(msg)
            last_following = current_following

        # مراقبة الستوري الجديدة
        current_stories = cl.user_stories(target_user_id)
        current_story_id = current_stories[0].id if current_stories else None
        if current_story_id and current_story_id != last_story_id:
            msg = "🚨 تنبيه انستغرام: قامت بنشر ستوري جديدة الآن!"
            print(f"[!] {msg}")
            send_telegram_message(msg)
            last_story_id = current_story_id

        # الفاصل الزمنـي بين كل فحص وفحص (كل 10 دقائق مثلاً)
        time.sleep(600)

    except Exception as e:
        print(f"حدث خطأ مؤقت: {e}")
        time.sleep(60)