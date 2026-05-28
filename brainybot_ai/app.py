from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.redis import RedisStorage, DefaultKeyBuilder
from aiogram.client.default import DefaultBotProperties
from redis.asyncio import Redis

from config import Config


class BrainyBot:
    def __init__(self):
        self.redis = Redis(host=Config.REDIS_HOST, port=Config.REDIS_PORT, db=Config.REDIS_DB)
        self.storage = RedisStorage(redis=self.redis, key_builder=DefaultKeyBuilder(with_bot_id=True, with_destiny=True))
        self.bot = Bot(token=Config.BOT_TOKEN or "TEMP_TOKEN", default=DefaultBotProperties(parse_mode="HTML"))
        self.dp = Dispatcher(storage=self.storage)

    async def start(self):
        from middlewares.auth import AuthMiddleware
        self.dp.message.middleware(AuthMiddleware())

        from handlers import start, ai_chat, admin
        self.dp.include_router(start.router)
        self.dp.include_router(ai_chat.router)
        self.dp.include_router(admin.router)

        await self.dp.start_polling(self.bot)

    async def close(self):
        await self.storage.close()
        await self.redis.close()
        await self.bot.session.close()


bot_app = BrainyBot()
