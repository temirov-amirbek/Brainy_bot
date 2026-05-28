from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext

from states.user import UserStates

router = Router()


@router.callback_query(F.data == "menu_ai_chat")
async def start_ai_chat(callback: types.CallbackQuery, state: FSMContext):
    data = await state.get_data()
    lang = data.get("lang", "uz")
    
    texts = {
        "uz": "💬 <b>AI Chat rejimiga o'tildi.</b>\n\nIstalgan savolingizni yuboring, men professional tarzda javob beraman. Chiqish uchun /menu buyrug'ini yuboring.",
        "ru": "💬 <b>Переключено в режим AI Chat.</b>\n\nОтправьте любой вопрос, и я отвечу профессионально. Чтобы выйти, отправьте команду /menu.",
        "en": "💬 <b>Switched to AI Chat mode.</b>\n\nSend any question, and I will answer professionally. To exit, send the /menu command."
    }
    
    await callback.message.edit_text(texts[lang])
    await state.set_state(UserStates.ai_chat)
    await callback.answer()


@router.message(UserStates.ai_chat)
async def handle_ai_chat(message: types.Message, state: FSMContext):
    # Bu yerda AI service chaqiriladi
    await message.answer_chat_action("typing")
    # To be implemented in Services phase
    await message.answer("AI javobi (Tez orada...)")
