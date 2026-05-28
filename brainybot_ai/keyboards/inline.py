from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InlineKeyboardButton


def get_language_kb():
    builder = InlineKeyboardBuilder()
    builder.add(InlineKeyboardButton(text="🇺🇿 O'zbek", callback_data="lang_uz"))
    builder.add(InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru"))
    builder.add(InlineKeyboardButton(text="🇺🇸 English", callback_data="lang_en"))
    builder.adjust(1)
    return builder.as_markup()


def get_main_menu_kb(lang):
    texts = {
        "uz": {
            "ai_chat": "💬 AI Chat",
            "image_solver": "🖼 Rasm tahlili",
            "pdf_ai": "📄 PDF & Document AI",
            "premium": "💎 Premium",
            "profile": "👤 Profil",
            "settings": "⚙️ Sozlamalar"
        },
        "ru": {
            "ai_chat": "💬 AI Чат",
            "image_solver": "🖼 Анализ фото",
            "pdf_ai": "📄 PDF & Document AI",
            "premium": "💎 Премиум",
            "profile": "👤 Профиль",
            "settings": "⚙️ Настройки"
        },
        "en": {
            "ai_chat": "💬 AI Chat",
            "image_solver": "🖼 Image Solver",
            "pdf_ai": "📄 PDF & Document AI",
            "premium": "💎 Premium",
            "profile": "👤 Profile",
            "settings": "⚙️ Settings"
        }
    }
    
    t = texts.get(lang, texts["uz"])
    builder = InlineKeyboardBuilder()
    builder.add(InlineKeyboardButton(text=t["ai_chat"], callback_data="menu_ai_chat"))
    builder.add(InlineKeyboardButton(text=t["image_solver"], callback_data="menu_image_solver"))
    builder.add(InlineKeyboardButton(text=t["pdf_ai"], callback_data="menu_pdf_ai"))
    builder.add(InlineKeyboardButton(text=t["premium"], callback_data="menu_premium"))
    builder.add(InlineKeyboardButton(text=t["profile"], callback_data="menu_profile"))
    builder.add(InlineKeyboardButton(text=t["settings"], callback_data="menu_settings"))
    builder.adjust(2)
    return builder.as_markup()
