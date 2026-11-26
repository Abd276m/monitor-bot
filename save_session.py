from instagrapi import Client
from instagrapi.exceptions import TwoFactorRequired, ChallengeRequired

BOT_USERNAME = "__z81.a"
BOT_PASSWORD = "Yasoo1988"
SESSION_FILE = "ig_session.json"

client = Client()

try:
    print("جاري تسجيل الدخول من اللابتوب...")
    client.login(BOT_USERNAME, BOT_PASSWORD)
except TwoFactorRequired:
    code = input("أدخل رمز التحقق الثنائي (2FA): ").strip()
    client.two_factor_login(code)
except ChallengeRequired:
    print("تحدٍ أمني مطلوب: أكّد تسجيل الدخول من تطبيق إنستغرام على هاتفك ثم أعد التشغيل.")
    raise SystemExit(1)

client.dump_settings(SESSION_FILE)
print(f"تم حفظ الجلسة بنجاح في {SESSION_FILE}")