# -*- coding: utf-8 -*-
"""
Telegram-бот: погода + курс валют, интерфейс на 5 языках
(русский, английский, узбекский, корейский, арабский).

Как запустить:
1. pip install -r requirements.txt
2. Создать файл .env (см. .env.example) и вписать туда токен бота
3. python bot.py

Токен бота получить у @BotFather в Telegram.
"""

import json
import logging
import os
from pathlib import Path

import httpx
from dotenv import load_dotenv
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)
from telegram.request import HTTPXRequest

from translations import LANGUAGES, TEXT, WEATHER_DESC, WMO_CODE_MAP

# ---------------------------------------------------------------------------
# Настройка логирования
# ---------------------------------------------------------------------------
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
# Необязательный прокси для доступа к Telegram (если api.telegram.org
# заблокирован/недоступен у вашего провайдера напрямую).
# Пример значения в .env: PROXY_URL=socks5://127.0.0.1:1080
# или PROXY_URL=http://127.0.0.1:8080
PROXY_URL = os.getenv("PROXY_URL")

DATA_FILE = Path(__file__).parent / "users_lang.json"

# Валюты, которые показываем (относительно USD и EUR)
TARGET_CURRENCIES = ["UZS", "RUB", "EUR", "KRW", "AED", "USD"]

# Состояние: ждём ли от пользователя ввод города
WAITING_CITY_USERS = set()


# ---------------------------------------------------------------------------
# Хранение выбранного языка пользователя (простой JSON-файл)
# ---------------------------------------------------------------------------
def load_user_langs() -> dict:
    if DATA_FILE.exists():
        try:
            return json.loads(DATA_FILE.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def save_user_langs(data: dict) -> None:
    DATA_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


USER_LANGS = load_user_langs()


def get_lang(user_id: int) -> str:
    return USER_LANGS.get(str(user_id), "ru")


def set_lang(user_id: int, lang: str) -> None:
    USER_LANGS[str(user_id)] = lang
    save_user_langs(USER_LANGS)


def t(user_id: int, key: str) -> str:
    lang = get_lang(user_id)
    return TEXT[lang][key]


# ---------------------------------------------------------------------------
# Клавиатуры
# ---------------------------------------------------------------------------
def language_inline_keyboard() -> InlineKeyboardMarkup:
    buttons = [
        InlineKeyboardButton(name, callback_data=f"setlang:{code}")
        for code, name in LANGUAGES.items()
    ]
    # По 2 кнопки в ряд
    rows = [buttons[i : i + 2] for i in range(0, len(buttons), 2)]
    return InlineKeyboardMarkup(rows)


def main_menu_keyboard(user_id: int) -> ReplyKeyboardMarkup:
    lang = get_lang(user_id)
    txt = TEXT[lang]
    keyboard = [
        [txt["menu_weather"], txt["menu_currency"]],
        [txt["menu_language"], txt["menu_help"]],
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


# ---------------------------------------------------------------------------
# Внешние API (без ключей): Open-Meteo (погода) и open.er-api.com (валюты)
# ---------------------------------------------------------------------------
async def geocode_city(city: str):
    """Находит координаты города через Open-Meteo Geocoding API."""
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {"name": city, "count": 1, "language": "ru", "format": "json"}
    async with httpx.AsyncClient(timeout=10) as client:
        resp = await client.get(url, params=params)
        resp.raise_for_status()
        data = resp.json()
    results = data.get("results")
    if not results:
        return None
    r = results[0]
    return {
        "lat": r["latitude"],
        "lon": r["longitude"],
        "name": r.get("name", city),
        "country": r.get("country", ""),
    }


async def fetch_weather(lat: float, lon: float):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,apparent_temperature,relative_humidity_2m,wind_speed_10m,weather_code",
    }
    async with httpx.AsyncClient(timeout=10) as client:
        resp = await client.get(url, params=params)
        resp.raise_for_status()
        return resp.json().get("current", {})


async def fetch_currency_rates():
    """Бесплатный API без ключа: базовая валюта USD."""
    url = "https://open.er-api.com/v6/latest/USD"
    async with httpx.AsyncClient(timeout=10) as client:
        resp = await client.get(url)
        resp.raise_for_status()
        return resp.json().get("rates", {})


# ---------------------------------------------------------------------------
# Хендлеры команд
# ---------------------------------------------------------------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if str(user_id) not in USER_LANGS:
        await update.message.reply_text(
            TEXT["ru"]["welcome"], reply_markup=language_inline_keyboard()
        )
    else:
        await update.message.reply_text(
            t(user_id, "welcome").split("\n\n")[0],
            reply_markup=main_menu_keyboard(user_id),
        )


async def language_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌐 " + "/".join(LANGUAGES.values()), reply_markup=language_inline_keyboard()
    )


async def set_language_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    lang_code = query.data.split(":")[1]
    user_id = query.from_user.id
    set_lang(user_id, lang_code)
    await query.edit_message_text(TEXT[lang_code]["lang_set"])
    await context.bot.send_message(
        chat_id=user_id,
        text=TEXT[lang_code]["help"],
        reply_markup=main_menu_keyboard(user_id),
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    await update.message.reply_text(t(user_id, "help"), reply_markup=main_menu_keyboard(user_id))


async def weather_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    # Если город передан сразу как аргумент команды: /weather Ташкент
    if context.args:
        city = " ".join(context.args)
        await send_weather(update, user_id, city)
    else:
        WAITING_CITY_USERS.add(user_id)
        await update.message.reply_text(t(user_id, "ask_city"))


async def send_weather(update: Update, user_id: int, city: str):
    lang = get_lang(user_id)
    loading_msg = await update.message.reply_text(t(user_id, "loading"))
    try:
        geo = await geocode_city(city)
        if not geo:
            await loading_msg.edit_text(t(user_id, "city_not_found"))
            return
        current = await fetch_weather(geo["lat"], geo["lon"])
        code = current.get("weather_code", -1)
        desc_key = WMO_CODE_MAP.get(code, "unknown")
        desc = WEATHER_DESC[lang][desc_key]

        txt = TEXT[lang]
        location_label = geo["name"] + (f", {geo['country']}" if geo["country"] else "")
        message = (
            f"{txt['weather_in'].format(city=location_label)}\n\n"
            f"{desc}\n"
            f"{txt['temp']}: {current.get('temperature_2m', '?')}°C\n"
            f"{txt['feels']}: {current.get('apparent_temperature', '?')}°C\n"
            f"{txt['wind']}: {current.get('wind_speed_10m', '?')} км/ч\n"
            f"{txt['humidity']}: {current.get('relative_humidity_2m', '?')}%"
        )
        await loading_msg.edit_text(message)
    except Exception as e:
        logger.exception("Weather fetch failed: %s", e)
        await loading_msg.edit_text(t(user_id, "error"))


async def currency_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    loading_msg = await update.message.reply_text(t(user_id, "loading"))
    try:
        rates = await fetch_currency_rates()
        if not rates:
            await loading_msg.edit_text(t(user_id, "error"))
            return
        lines = [t(user_id, "currency_title"), ""]
        # 1 USD = X ...
        lines.append("1 USD =")
        for cur in TARGET_CURRENCIES:
            if cur == "USD" or cur not in rates:
                continue
            lines.append(f"  {rates[cur]:.2f} {cur}")
        # 1 EUR = X UZS / RUB (наиболее востребованные пары)
        eur_rate = rates.get("EUR")
        if eur_rate:
            usd_per_eur = 1 / eur_rate
            lines.append("\n1 EUR =")
            for cur in ["UZS", "RUB", "USD", "KRW", "AED"]:
                if cur in rates:
                    lines.append(f"  {rates[cur] * usd_per_eur:.2f} {cur}")
        await loading_msg.edit_text("\n".join(lines))
    except Exception as e:
        logger.exception("Currency fetch failed: %s", e)
        await loading_msg.edit_text(t(user_id, "error"))


# ---------------------------------------------------------------------------
# Обработка текстовых сообщений (кнопки главного меню + ввод города)
# ---------------------------------------------------------------------------
async def text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    text = update.message.text.strip()
    lang = get_lang(user_id)
    txt = TEXT[lang]

    # Пользователь только что нажал "Погода" и должен ввести город
    if user_id in WAITING_CITY_USERS:
        WAITING_CITY_USERS.discard(user_id)
        await send_weather(update, user_id, text)
        return

    if text == txt["menu_weather"]:
        WAITING_CITY_USERS.add(user_id)
        await update.message.reply_text(txt["ask_city"])
    elif text == txt["menu_currency"]:
        await currency_command(update, context)
    elif text == txt["menu_language"]:
        await language_command(update, context)
    elif text == txt["menu_help"]:
        await help_command(update, context)
    else:
        # Неизвестный текст — считаем, что это может быть название города
        await send_weather(update, user_id, text)


# ---------------------------------------------------------------------------
# Точка входа
# ---------------------------------------------------------------------------
def main():
    if not BOT_TOKEN:
        raise RuntimeError(
            "Не найден BOT_TOKEN. Создайте файл .env (см. .env.example) "
            "и укажите там токен от @BotFather."
        )

    builder = Application.builder().token(BOT_TOKEN)

    if PROXY_URL:
        logger.info("Использую прокси для подключения к Telegram: %s", PROXY_URL)
        request = HTTPXRequest(proxy=PROXY_URL, connect_timeout=15, read_timeout=15)
        get_updates_request = HTTPXRequest(proxy=PROXY_URL, connect_timeout=15, read_timeout=15)
        builder = builder.request(request).get_updates_request(get_updates_request)

    application = builder.build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("weather", weather_command))
    application.add_handler(CommandHandler("currency", currency_command))
    application.add_handler(CommandHandler("language", language_command))
    application.add_handler(CallbackQueryHandler(set_language_callback, pattern=r"^setlang:"))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text_handler))

    logger.info("Бот запущен, ожидаю сообщения...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
