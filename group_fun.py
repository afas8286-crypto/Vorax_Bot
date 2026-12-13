"""Safe, non-monetary group activities for VØRAX."""
from __future__ import annotations
import random

RPS_LABELS = {"rock": "سنگ 🪨", "paper": "کاغذ 📄", "scissors": "قیچی ✂️"}
RPS_BEATS = {"rock": "scissors", "scissors": "paper", "paper": "rock"}


def rps_keyboard():
    return {"inline_keyboard": [[
        {"text": "🪨 سنگ", "callback_data": "rps:rock"},
        {"text": "📄 کاغذ", "callback_data": "rps:paper"},
        {"text": "✂️ قیچی", "callback_data": "rps:scissors"},
    ]]}


def play_rps(choice: str, bot_choice: str | None = None) -> str:
    if choice not in RPS_LABELS:
        return "انتخاب نامعتبر است؛ یکی از سنگ، کاغذ یا قیچی را بزن."
    bot_choice = bot_choice or random.choice(tuple(RPS_LABELS))
    if bot_choice not in RPS_LABELS:
        raise ValueError("invalid bot choice")
    if choice == bot_choice:
        outcome = "مساوی شد! دوباره امتحان کن."
    elif RPS_BEATS[choice] == bot_choice:
        outcome = "این دور را بردی! 🎉"
    else:
        outcome = "این دور را من بردم؛ دور بعدی با تو!"
    return f"تو: {RPS_LABELS[choice]}\nVØRAX: {RPS_LABELS[bot_choice]}\n{outcome}"


def apply_rps_callback(data: str):
    if not isinstance(data, str) or not data.startswith("rps:"):
        return None
    choice = data.split(":", 1)[1]
    if choice not in RPS_LABELS:
        return "دکمه معتبر نیست."
    return play_rps(choice)


def _split_names(raw: str) -> list[str]:
    names = [name.strip()[:32] for name in raw.replace("،", ",").split(",") if name.strip()]
    if len(names) < 2:
        raise ValueError("حداقل دو نام را با ویرگول جدا کن.")
    if len(names) > 20:
        raise ValueError("در هر بار حداکثر ۲۰ نام وارد کن.")
    if len({n.casefold() for n in names}) != len(names):
        raise ValueError("نام تکراری وجود دارد؛ هر نفر را فقط یک بار بنویس.")
    return names


def handle_group_fun(command: str, args: list[str] | None = None):
    args = args or []
    key = command.strip().lower()
    if key in ("/تاس", "تاس", "/dice"):
        value = random.randint(1, 6)
        faces = ("⚀", "⚁", "⚂", "⚃", "⚄", "⚅")
        return f"🎲 عدد تصادفی تاس: {value} {faces[value-1]}"
    if key in ("/سنگ-کاغذ-قیچی", "/سنگکاغذقیچی", "/rps"):
        return "یکی را انتخاب کن؛ نتیجه همین‌جا در گروه نمایش داده می‌شود.", rps_keyboard()
    if key in ("/تیم", "/team", "/نوبت-تصادفی", "/نوبت", "/turns"):
        try:
            names = _split_names(" ".join(args))
        except ValueError as exc:
            return str(exc)
        random.shuffle(names)
        if key in ("/تیم", "/team"):
            return "👥 تقسیم گروهی\nتیم آبی: " + "، ".join(names[::2]) + "\nتیم نارنجی: " + "، ".join(names[1::2])
        return "🔀 ترتیب نوبت‌ها:\n" + "\n".join(f"{i}. {name}" for i, name in enumerate(names, 1))
    if key in ("/پانتومیم", "/charades"):
        word = random.choice(("کتابخانه", "دوچرخه", "باران", "آشپز", "فضانورد", "کوه‌نورد", "عکاس", "زنبور"))
        return f"🎭 موضوع پانتومیم: {word}\nبدون حرف زدن اجرا کن تا بقیه حدس بزنند."
    if key in ("/سؤال-گروه", "/سوال-گروه", "/موضوع", "/prompt"):
        prompts = ("اگر می‌توانستی یک مهارت تازه یاد بگیری، چه چیزی انتخاب می‌کردی؟", "بهترین ایده برای یک گردش گروهی کم‌هزینه چیست؟", "کدام اختراع کوچک زندگی روزمره را بهتر می‌کند؟", "یک کتاب یا فیلم مناسب برای پیشنهاد به دوستان چیست؟")
        return "💬 موضوع گفت‌وگوی گروه:\n" + random.choice(prompts)
    if key in ("/داستان", "/story"):
        starts = ("صبحی که همهٔ ساعت‌های شهر پنج دقیقه عقب ماندند، یک نامهٔ عجیب پیدا شد...", "در کتابخانهٔ قدیمی، کتابی باز شد که نام یکی از اعضای گروه روی جلدش بود...", "گروهی از دوستان یک نقشه پیدا کردند؛ اما هیچ‌کدام نمی‌دانستند مقصد کجاست...")
        return "📖 شروع داستان گروهی:\n" + random.choice(starts) + "\nهر نفر یک جمله اضافه کند."
    if key in ("/چالش-کلمه", "/واژه", "/word"):
        return "🔤 چالش واژه: حروف «ب ت ا ک» را مرتب کن.\nپاسخ را با /پاسخ-واژه کتاب بفرست."
    if key in ("/ایموجی", "/emoji"):
        return "🧩 حدس ایموجی: 📚 + 🏫\nپاسخ را با /پاسخ-ایموجی مدرسه بفرست."
    if key in ("/ریاضی-سریع", "/ریاضی", "/math"):
        return "🧠 چالش ریاضی: ۷ × ۸ چند می‌شود؟\nپاسخ را با /جواب-ریاضی ۵۶ بفرست."
    if key in ("/دانستنی", "/fact"):
        facts = ("اختاپوس سه قلب دارد.", "زنبورها برای نشان دادن جهت غذا از حرکت‌های ویژه استفاده می‌کنند.", "اثر انگشت هر فرد الگوی منحصربه‌فردی دارد.", "نور خورشید حدود هشت دقیقه طول می‌کشد تا به زمین برسد.")
        return "🌟 دانستنی کوتاه:\n" + random.choice(facts)
    if key in ("/انرژی", "/انگیزه", "/motivate"):
        messages = ("قدم‌های کوچک و پیوسته هم پیشرفت واقعی می‌سازند. 🌱", "لازم نیست همه‌چیز را یک‌باره بلد باشی؛ از یک قدم شروع کن. ✨", "همکاری خوب یعنی هرکس فرصتی برای شنیده‌شدن داشته باشد. 🤝")
        return random.choice(messages)
    if key in ("/این-یا-اون", "/انتخاب", "/this-or-that"):
        a, b = random.choice((("کتاب 📚", "فیلم 🎬"), ("کوه 🏔️", "دریا 🌊"), ("صبح 🌅", "شب 🌙"), ("سفر 🚆", "خانه 🏡")))
        return f"🤔 این یا اون؟\n۱) {a}\n۲) {b}\nشمارهٔ انتخابت و دلیلش را بگو."
    if key in ("/حدس-حیوان", "/حیوان", "/animal"):
        clue, _answer = random.choice((("گردن بلندی دارم و برگ می‌خورم.", "زرافه"), ("در آب زندگی می‌کنم و هشت بازو دارم.", "اختاپوس"), ("شب‌ها بیشتر فعال هستم و پرواز می‌کنم.", "خفاش"), ("کیسه‌ای برای نگهداری نوزادم دارم.", "کانگورو")))
        return "🐾 حدس حیوان: " + clue + "\nپاسخ را در گروه حدس بزنید."
    if key in ("/موضوع-نقاشی", "/نقاشی", "/draw"):
        return "🎨 موضوع نقاشی: " + random.choice(("یک شهر شناور روی ابرها", "خانه‌ای برای یک ربات مهربان", "حیوانی خیالی با سه ویژگی عجیب", "پارکی در سیاره‌ای دیگر", "وسیله‌ای که هنوز اختراع نشده است"))
    if key in ("/جمله-ناقص", "/جمله", "/finish"):
        return "✍️ جمله را کامل کن: «اگر یک روز همه می‌توانستند یک مهارت تازه یاد بگیرند، من ...»"
    if key in ("/اسم-کشور", "/کشور", "/country"):
        return "🌍 چالش نام کشور: یک کشور با حرف «م» نام ببر؛ نفر بعدی با حرف آخر نام تو ادامه دهد."
    if key in ("/کلمه-زنجیره", "/زنجیره", "/chain"):
        return "🔗 زنجیرهٔ واژه: با «باران» شروع کن؛ نفر بعد باید واژه‌ای با حرف آخر واژهٔ قبلی بگوید."
    if key in ("/چیستان-سریع", "/چیستان", "/quick-riddle"):
        question, _answer = random.choice((("کلید دارد اما قفل باز نمی‌کند؟", "پیانو"), ("پر از سوراخ است اما آب را نگه می‌دارد؟", "اسفنج"), ("هرچه خشک می‌کند خیس‌تر می‌شود؟", "حوله")))
        return "🧩 چیستان سریع: " + question + "\nپاسخ را در گروه حدس بزنید."
    if key in ("/حافظه-کوتاه", "/حافظه", "/memory"):
        sequence = random.choice(("۳ - ۸ - ۱ - ۶", "۲ - ۹ - ۴ - ۷", "۵ - ۱ - ۸ - ۳"))
        return f"🧠 آزمون حافظه: این عددها را چند ثانیه نگاه کن: {sequence}\nسپس بدون نگاه‌کردن، آن‌ها را به همان ترتیب بنویس."
    if key in ("/تمرین-تمرکز", "/تمرکز", "/focus"):
        return "⏱️ تمرین تمرکز: " + random.choice(("در ۲۰ ثانیه پنج چیز آبی اطرافت را نام ببر.", "سه واژه با حرف «س» بنویس.", "چهار نام خوراکی بدون تکرار بنویس."))
    if key in ("/ایده-گروهی", "/ایده", "/group-idea"):
        return "💡 مأموریت همکاری: " + random.choice(("برای کتابخانهٔ کلاس یک طرح ساده پیشنهاد دهید.", "یک بازی رومیزی تازه با سه قانون طراحی کنید.", "برای مرتب‌تر شدن گروه سه پیشنهاد بدهید.", "داستانی بسازید که هر نفر یک جمله اضافه کند."))
    if key in ("/نقش-بازی", "/نقش", "/role"):
        roles = random.choice(("خبرنگار و دانشمند", "راهنمای موزه و بازدیدکننده", "مخترع و آزمایشگر", "کتابدار و خواننده"))
        return "🎭 گفت‌وگوی نمایشی دوستانه: دو نفر نقش «" + roles + "» را بازی کنند؛ هر نفر سه جمله بگوید."
    if key in ("/نظرسنجی-متنی", "/رأی", "/رای", "/poll-text"):
        topic = random.choice(("برای برنامهٔ گروه کدام بهتر است؟\n۱) مسابقهٔ دانستنی\n۲) داستان گروهی\n۳) بازی واژه", "کدام موضوع را بیشتر دوست دارید؟\n۱) فناوری\n۲) طبیعت\n۳) هنر"))
        return "📊 نظرسنجی متنی (غیررسمی):\n" + topic + "\nشمارهٔ انتخابت را بفرست."
    return None
