# -*- coding: utf-8 -*-
"""
Переводы интерфейса бота на 5 языков:
ru - русский, en - английский, uz - узбекский, ko - корейский, ar - арабский
"""

LANGUAGES = {
    "ru": "🇷🇺 Русский",
    "en": "🇬🇧 English",
    "uz": "🇺🇿 O'zbekcha",
    "ko": "🇰🇷 한국어",
    "ar": "🇸🇦 العربية",
}

TEXT = {
    "ru": {
        "welcome": "Привет! 👋 Я бот погоды и курсов валют.\n\nВыберите язык интерфейса:",
        "lang_set": "✅ Язык установлен: Русский",
        "menu_weather": "🌤 Погода",
        "menu_currency": "💱 Курс валют",
        "menu_language": "🌐 Сменить язык",
        "menu_help": "❓ Помощь",
        "ask_city": "🏙 Введите название города (например: Ташкент):",
        "help": (
            "Я умею:\n"
            "🌤 Показывать текущую погоду в любом городе мира\n"
            "💱 Показывать актуальный курс валют (USD, EUR, RUB, UZS, KRW, AED)\n"
            "🌐 Общаться на 5 языках: русский, английский, узбекский, корейский, арабский\n\n"
            "Команды:\n"
            "/start — перезапустить бота\n"
            "/weather — узнать погоду\n"
            "/currency — курс валют\n"
            "/language — сменить язык\n"
            "/help — эта справка"
        ),
        "currency_title": "💱 Актуальный курс валют:",
        "weather_in": "Погода в городе {city}:",
        "temp": "🌡 Температура",
        "feels": "🤔 Ощущается как",
        "wind": "💨 Ветер",
        "humidity": "💧 Влажность",
        "city_not_found": "😕 Город не найден. Проверьте название и попробуйте снова.",
        "error": "⚠️ Произошла ошибка. Попробуйте позже.",
        "loading": "⏳ Секунду, ищу данные...",
    },
    "en": {
        "welcome": "Hi! 👋 I'm a weather & currency exchange bot.\n\nChoose your language:",
        "lang_set": "✅ Language set: English",
        "menu_weather": "🌤 Weather",
        "menu_currency": "💱 Exchange rate",
        "menu_language": "🌐 Change language",
        "menu_help": "❓ Help",
        "ask_city": "🏙 Enter a city name (e.g. London):",
        "help": (
            "I can:\n"
            "🌤 Show current weather in any city in the world\n"
            "💱 Show up-to-date exchange rates (USD, EUR, RUB, UZS, KRW, AED)\n"
            "🌐 Chat in 5 languages: Russian, English, Uzbek, Korean, Arabic\n\n"
            "Commands:\n"
            "/start — restart the bot\n"
            "/weather — check weather\n"
            "/currency — exchange rates\n"
            "/language — change language\n"
            "/help — this help message"
        ),
        "currency_title": "💱 Current exchange rates:",
        "weather_in": "Weather in {city}:",
        "temp": "🌡 Temperature",
        "feels": "🤔 Feels like",
        "wind": "💨 Wind",
        "humidity": "💧 Humidity",
        "city_not_found": "😕 City not found. Check the spelling and try again.",
        "error": "⚠️ Something went wrong. Please try again later.",
        "loading": "⏳ One second, fetching data...",
    },
    "uz": {
        "welcome": "Salom! 👋 Men ob-havo va valyuta kursi botiman.\n\nTilni tanlang:",
        "lang_set": "✅ Til o'rnatildi: O'zbekcha",
        "menu_weather": "🌤 Ob-havo",
        "menu_currency": "💱 Valyuta kursi",
        "menu_language": "🌐 Tilni o'zgartirish",
        "menu_help": "❓ Yordam",
        "ask_city": "🏙 Shahar nomini kiriting (masalan: Toshkent):",
        "help": (
            "Men quyidagilarni bilaman:\n"
            "🌤 Dunyodagi istalgan shahar ob-havosini ko'rsatish\n"
            "💱 Dolzarb valyuta kurslarini ko'rsatish (USD, EUR, RUB, UZS, KRW, AED)\n"
            "🌐 5 tilda muloqot qilish: rus, ingliz, o'zbek, koreys, arab\n\n"
            "Buyruqlar:\n"
            "/start — botni qayta ishga tushirish\n"
            "/weather — ob-havoni bilish\n"
            "/currency — valyuta kursi\n"
            "/language — tilni o'zgartirish\n"
            "/help — ushbu yordam"
        ),
        "currency_title": "💱 Dolzarb valyuta kurslari:",
        "weather_in": "{city} shahridagi ob-havo:",
        "temp": "🌡 Harorat",
        "feels": "🤔 Sezilishi",
        "wind": "💨 Shamol",
        "humidity": "💧 Namlik",
        "city_not_found": "😕 Shahar topilmadi. Nomini tekshirib, qayta urinib ko'ring.",
        "error": "⚠️ Xatolik yuz berdi. Keyinroq urinib ko'ring.",
        "loading": "⏳ Bir soniya, ma'lumot qidiryapman...",
    },
    "ko": {
        "welcome": "안녕하세요! 👋 저는 날씨 및 환율 봇입니다.\n\n언어를 선택하세요:",
        "lang_set": "✅ 언어가 설정되었습니다: 한국어",
        "menu_weather": "🌤 날씨",
        "menu_currency": "💱 환율",
        "menu_language": "🌐 언어 변경",
        "menu_help": "❓ 도움말",
        "ask_city": "🏙 도시 이름을 입력하세요 (예: 서울):",
        "help": (
            "제가 할 수 있는 일:\n"
            "🌤 전 세계 모든 도시의 현재 날씨 보기\n"
            "💱 최신 환율 보기 (USD, EUR, RUB, UZS, KRW, AED)\n"
            "🌐 5개 언어로 대화 가능: 러시아어, 영어, 우즈베크어, 한국어, 아랍어\n\n"
            "명령어:\n"
            "/start — 봇 재시작\n"
            "/weather — 날씨 확인\n"
            "/currency — 환율 확인\n"
            "/language — 언어 변경\n"
            "/help — 도움말 보기"
        ),
        "currency_title": "💱 현재 환율:",
        "weather_in": "{city}의 날씨:",
        "temp": "🌡 기온",
        "feels": "🤔 체감온도",
        "wind": "💨 바람",
        "humidity": "💧 습도",
        "city_not_found": "😕 도시를 찾을 수 없습니다. 철자를 확인하고 다시 시도하세요.",
        "error": "⚠️ 오류가 발생했습니다. 나중에 다시 시도해 주세요.",
        "loading": "⏳ 잠시만요, 데이터를 찾고 있습니다...",
    },
    "ar": {
        "welcome": "مرحباً! 👋 أنا بوت الطقس وأسعار الصرف.\n\nاختر اللغة:",
        "lang_set": "✅ تم ضبط اللغة: العربية",
        "menu_weather": "🌤 الطقس",
        "menu_currency": "💱 سعر الصرف",
        "menu_language": "🌐 تغيير اللغة",
        "menu_help": "❓ مساعدة",
        "ask_city": "🏙 أدخل اسم المدينة (مثال: دبي):",
        "help": (
            "يمكنني:\n"
            "🌤 عرض حالة الطقس الحالية لأي مدينة في العالم\n"
            "💱 عرض أسعار الصرف المحدثة (USD, EUR, RUB, UZS, KRW, AED)\n"
            "🌐 التحدث بـ 5 لغات: الروسية، الإنجليزية، الأوزبكية، الكورية، العربية\n\n"
            "الأوامر:\n"
            "/start — إعادة تشغيل البوت\n"
            "/weather — معرفة الطقس\n"
            "/currency — أسعار الصرف\n"
            "/language — تغيير اللغة\n"
            "/help — هذه المساعدة"
        ),
        "currency_title": "💱 أسعار الصرف الحالية:",
        "weather_in": "الطقس في {city}:",
        "temp": "🌡 درجة الحرارة",
        "feels": "🤔 الإحساس الحراري",
        "wind": "💨 الرياح",
        "humidity": "💧 الرطوبة",
        "city_not_found": "😕 لم يتم العثور على المدينة. تحقق من الاسم وحاول مرة أخرى.",
        "error": "⚠️ حدث خطأ ما. حاول مرة أخرى لاحقاً.",
        "loading": "⏳ لحظة، جارٍ البحث عن البيانات...",
    },
}

# Описание погодных условий (WMO weather codes) на 5 языках
WEATHER_DESC = {
    "ru": {
        "clear": "Ясно ☀️", "mainly_clear": "Малооблачно 🌤",
        "cloudy": "Облачно ☁️", "overcast": "Пасмурно ☁️",
        "fog": "Туман 🌫", "drizzle": "Морось 🌦",
        "rain": "Дождь 🌧", "snow": "Снег 🌨",
        "showers": "Ливень 🌧", "thunderstorm": "Гроза ⛈",
        "unknown": "Неизвестно",
    },
    "en": {
        "clear": "Clear ☀️", "mainly_clear": "Mostly clear 🌤",
        "cloudy": "Cloudy ☁️", "overcast": "Overcast ☁️",
        "fog": "Fog 🌫", "drizzle": "Drizzle 🌦",
        "rain": "Rain 🌧", "snow": "Snow 🌨",
        "showers": "Showers 🌧", "thunderstorm": "Thunderstorm ⛈",
        "unknown": "Unknown",
    },
    "uz": {
        "clear": "Ochiq ☀️", "mainly_clear": "Deyarli ochiq 🌤",
        "cloudy": "Bulutli ☁️", "overcast": "Bulutli havo ☁️",
        "fog": "Tuman 🌫", "drizzle": "Mayda yomg'ir 🌦",
        "rain": "Yomg'ir 🌧", "snow": "Qor 🌨",
        "showers": "Jala 🌧", "thunderstorm": "Momaqaldiroq ⛈",
        "unknown": "Noma'lum",
    },
    "ko": {
        "clear": "맑음 ☀️", "mainly_clear": "대체로 맑음 🌤",
        "cloudy": "흐림 ☁️", "overcast": "구름 많음 ☁️",
        "fog": "안개 🌫", "drizzle": "이슬비 🌦",
        "rain": "비 🌧", "snow": "눈 🌨",
        "showers": "소나기 🌧", "thunderstorm": "뇌우 ⛈",
        "unknown": "알 수 없음",
    },
    "ar": {
        "clear": "صافٍ ☀️", "mainly_clear": "صافٍ غالباً 🌤",
        "cloudy": "غائم ☁️", "overcast": "غائم كلياً ☁️",
        "fog": "ضباب 🌫", "drizzle": "رذاذ 🌦",
        "rain": "مطر 🌧", "snow": "ثلج 🌨",
        "showers": "زخات مطر 🌧", "thunderstorm": "عاصفة رعدية ⛈",
        "unknown": "غير معروف",
    },
}

# Сопоставление кодов WMO с ключами из WEATHER_DESC
WMO_CODE_MAP = {
    0: "clear",
    1: "mainly_clear", 2: "cloudy", 3: "overcast",
    45: "fog", 48: "fog",
    51: "drizzle", 53: "drizzle", 55: "drizzle",
    56: "drizzle", 57: "drizzle",
    61: "rain", 63: "rain", 65: "rain",
    66: "rain", 67: "rain",
    71: "snow", 73: "snow", 75: "snow", 77: "snow",
    80: "showers", 81: "showers", 82: "showers",
    85: "snow", 86: "snow",
    95: "thunderstorm", 96: "thunderstorm", 99: "thunderstorm",
}
