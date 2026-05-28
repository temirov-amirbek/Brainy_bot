from typing import Any, Awaitable, Callable, Dict
from aiogram import BaseMiddleware
from aiogram.types import Message, TelegramObject
from services.user_service import user_service

class AuthMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any],
    ) -> Any:
        if isinstance(event, Message):
            user = await user_service.get_or_create_user(
                event.from_user.id,
                event.from_user.username,
                event.from_user.full_name
            )
            data["user"] = user
            
            if user.is_banned:
                return await event.answer("Siz botdan foydalanishdan chetlatilgansiz.")
                
        return await handler(event, data)
