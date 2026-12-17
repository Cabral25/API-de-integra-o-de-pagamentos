import uuid
import httpx

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.models import User, Transaction, PaymentStatus
from app.schemas import PaymentCreate, PaymentResponse
from app.auth import get_current_user
from app.services.pagsmile import create_payment


router = APIRouter(prefix='/payments', tags=['Payments'])


@router.post('/', response_model=PaymentResponse, status_code=status.HTTP_201_CREATED)
async def create_new_payment(
    payment: PaymentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    pass