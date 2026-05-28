from aiogram import Router, types, F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext

from keyboards.inline import get_language_kb, get_main_menu_kb
from states.user import UserStates

router = Router()


@router.message(CommandStart())
async def cmd_start(message: types.Message, state: FSMContext):
    await state.clear()
    welcome_text = (
        "👋 <b>BrainyBot AI-ga xush kelibsiz!</b>\n\n"
        "Men sizning universal AI yordamchingizman. Savollarga javob berish, rasmlarni tahlil qilish va PDF hujjatlar bilan ishlashda yordam beraman.\n\n"
        "Iltimos, davom etish uchun tilni tanlang:\n\n"
        "--- \n\n"
        "👋 <b>Добро пожаловать в BrainyBot AI!</b>\n"
        "Выберите язык, чтобы продолжить:\n\n"
        "--- \n\n"
        "👋 <b>Welcome to BrainyBot AI!</b>\n"
        "Please select a language to continue:"
    )
    await message.answer(welcome_text, reply_markup=get_language_kb())
    await state.set_state(UserStates.choosing_language)


@router.callback_query(F.data.startswith("lang_"))
async def set_language(callback: types.CallbackQuery, state: FSMContext):
    lang = callback.data.split("_")[1]
    await state.update_data(lang=lang)
    
    texts = {
        "uz": "✅ Til tanlandi! Asosiy menyudan foydalanishingiz mumkin.",
        "ru": "✅ Язык выбран! Вы можете использовать главное меню.",
        "en": "✅ Language selected! You can use the main menu."
    }
    
    await callback.message.edit_text(texts[lang], reply_markup=get_main_menu_kb(lang))
    await state.set_state(UserStates.main_menu)
    await callback.answer()
