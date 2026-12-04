from sqlalchemy import Column, Integer, String, Boolean, Text, ForeignKey, DateTime, Numeric, func, Enum
from sqlalchemy.orm import relationship
from app.database import Base

from enum import Enum


class PaymentStatus(str, Enum):
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    PAID = "PAID"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    EXPIRED = "EXPIRED"


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String)
    hashed_password = Column(String, nullable=False)
    transactions = relationship('Transaction', back_populates='users')
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())



class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    user = relationship('User', back_populates='transactions')
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    out_trade_no = Column(String, unique=True, index=True, nullable=False) # <--- o que é isso?
    trade_no = Column(String, nullable=True)  # retorno da Pagsmile
    amount = Column(Numeric(10, 2), nullable=False)
    subject = Column(String, nullable=False)
    status = Column(Enum(PaymentStatus), default=PaymentStatus.PENDING, nullable=False)
    checkout_url = Column(String, nullable=True)
    pay_url = Column(String, nullable=True)  # link de pagamento, se houver
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(),  onupdate=func.now())