from sqlalchemy import select, update
from database.db import async_session
from database.models import User, History

class UserService:
    @staticmethod
    async def get_or_create_user(user_id, username=None, full_name=None):
        async with async_session() as session:
            result = await session.execute(select(User).where(User.id == user_id))
            user = result.scalar_one_or_none()
            
            if not user:
                user = User(id=user_id, username=username, full_name=full_name)
                session.add(user)
                await session.commit()
                await session.refresh(user)
            return user

    @staticmethod
    async def add_history(user_id, role, content):
        async with async_session() as session:
            history = History(user_id=user_id, role=role, content=content)
            session.add(history)
            await session.commit()

    @staticmethod
    async def get_history(user_id, limit=10):
        async with async_session() as session:
            result = await session.execute(
                select(History)
                .where(History.user_id == user_id)
                .order_by(History.created_at.desc())
                .limit(limit)
            )
            return result.scalars().all()

user_service = UserService()
