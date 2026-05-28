from aiogram import Router, types, F
from aiogram.filters import Command
from config import Config

router = Router()

@router.message(Command("admin"), F.from_user.id.in_(Config.ADMIN_IDS))
async def admin_panel(message: types.Message):
    await message.answer(
        "👨‍💻 <b>Admin Panel</b>\n\n"
        "Statistika: /stats\n"
        "Xabar yuborish: /broadcast\n"
        "Userni ban qilish: /ban [id]\n"
        "Userni unban qilish: /unban [id]"
    )

@router.message(Command("stats"), F.from_user.id.in_(Config.ADMIN_IDS))
async def get_stats(message: types.Message):
    # Statistika bazadan olinadi
    await message.answer("📊 Statistika (Tez orada...)")
