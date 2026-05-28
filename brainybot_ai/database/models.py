from datetime import datetime
from sqlalchemy import Column, BigInteger, String, Boolean, DateTime, Integer, JSON, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class User(Base):
    __tablename__ = "users"

    id = Column(BigInteger, primary_key=True)
    username = Column(String, nullable=True)
    full_name = Column(String, nullable=True)
    language = Column(String, default="uz")
    is_premium = Column(Boolean, default=False)
    premium_until = Column(DateTime, nullable=True)
    tokens_used = Column(Integer, default=0)
    requests_count = Column(Integer, default=0)
    last_request_at = Column(DateTime, default=datetime.utcnow)
    is_banned = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    referral_by = Column(BigInteger, nullable=True)
    
    # Relationships
    history = relationship("History", back_populates="user")
    subscriptions = relationship("Subscription", back_populates="user")


class History(Base):
    __tablename__ = "history"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("users.id"))
    role = Column(String)  # user or assistant
    content = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="history")


class Subscription(Base):
    __tablename__ = "subscriptions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger, ForeignKey("users.id"))
    plan_type = Column(String)  # monthly, yearly, etc.
    amount = Column(Integer)
    status = Column(String)  # active, expired, pending
    starts_at = Column(DateTime, default=datetime.utcnow)
    ends_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="subscriptions")
