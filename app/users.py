from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.models import User
from app.schemas import UserCreate
from app.dependencies import get_db
from app.auth import hash_password, verify_password, create_access_token
from fastapi.security import OAuth2PasswordRequestForm


router = APIRouter(prefix='/users')


@router.post('/register', tags=['Users'], response_model='',  status_code=status.HTTP_201_CREATED)
def register(user: UserCreate, db: Session = Depends(get_db)):
    """Endpoint para criar um novo usuário."""

    existing_user = db.query(User).filter((User.username == user.username) | (User.email == user.email)).first()

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Usuário ou email já cadastrado."
        )
    
    db_user = User(
        username=user.username,
        email=user.email,
        password_hash=hash_password(user.password),
    )
    db.add(db_user)
    db.commit()
    return {'user_id': db_user.user_id, 'username': db_user.username, 'email': db_user.email}


@router.post('/login', tags=['Users'])
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """Endpoint para o login."""
    user = db.query(User).filter(User.username == form.username).first()
    if not user or not verify_password(form.password, user.password_hash):
        raise HTTPException(status_code=401, detail='Usuário ou senha incorretos.')

    if not user.is_active:
        raise HTTPException(status_code=404)
    
    token = create_access_token({'sub': str(user.user_id)})
    return {'access_token': token, 'token_type': 'bearer'}