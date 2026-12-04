from sqlalchemy import Column, Integer, String, Boolean, Text, ForeignKey, DateTime, Numeric, func
from app.database import Base

from datetime import datetime, timezone


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    out_trade_no = Column(String, unique=True, index=True, nullable=False) # <--- o que é isso?
    trade_no = Column(String, nullable=True)  # retorno da Pagsmile
    amount = Column(Numeric(10, 2), nullable=False)
    subject = Column(String, nullable=True)
    status = Column(String, default="PENDING")  # PENDING, PROCESSING, PAID, FAILED
    pay_url = Column(String, nullable=True)  # link de pagamento, se houver
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, onupdate=func.now())