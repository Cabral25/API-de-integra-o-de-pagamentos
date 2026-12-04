from pydantic import BaseModel, Field
from datetime import datetime


class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=8, max_length=25)


class PaymentCreate(BaseModel):
    amount: float = Field(gt=0, description='Valor do pagamento em reais')
    subject: str = Field(min_length=1, max_length=128, description='Descrição curta do pagamento')


class PaymentResponse(BaseModel):
    id: int
    out_trade_no: str
    trade_no: str | None = None
    amount: float
    subject: str | None = None
    status: str
    pay_url: str | None = None
    created_at: datetime
    updated_at: datetime | None = None