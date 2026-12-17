from datetime import datetime, timedelta, timezone
from pwdlib import PasswordHash
from jose import jwt, JWTError
from dotenv import load_dotenv
import os
from models import User

from fastapi import HTTPException, status, Depends, status
from fastapi.security import OAuth2PasswordBearer
from typing import Annotated

from sqlalchemy.orm import Session
from app.dependencies import get_db

# O OAuth2PasswordBearer é um helper do fastapi que faz duas coisas:
# Lê e retorna o token do header de requisição
# Integra com o Swagger (botão Authorize)
oauth2_scheme = OAuth2PasswordBearer()


load_dotenv()


# Chave secreta usada para assinar o token;
# protege o token
SECRET_KEY = os.getenv('SECRET_KEY')
# Algoritmo usado para assinar o token (usa a SECRET_KEY e uma função de hash segura),
# definido para HS256 (HMAC + SHA256); define como proteger o token
ALGORITHM = os.getenv('ALGORITHM')
# Define a data/hora que o token expira (definido pra 30 minutos),
# depois desse tempo, o token se torna inválido; define até quando vale o token
ACCESS_TOKENS_EXPIRE_MINUTES = os.getenv('ACCESS_TOKENS_EXPIRE_MINUTES')

password_hash = PasswordHash.recommended()
# Usa a configuração de hashing considerada segura atualmente.
# No caso do pwdlib, ele normalmente usa argon2id, que é um
# algoritmo moderno de hashing de senha


def hash_password(password: str):
    """
        Retorna o hash de password. O hash é a senha transformada
        em uma sequência de caracteres aleatórios
        determinados por um algoritmo (geralmente argon2).
    """
    return password_hash.hash(password)


def verify_password(password: str | bytes, hashed: str | bytes | None):
    """
        Compara a senha digitada com o hash dessa mesma
        senha guardada no banco de dados.
    """
    return password_hash.verify(password, hashed)


def create_access_token(data: dict):
    """
        Cria e retorna um token usado para identificar o usuário
        sem precisar de sessão no servidor. Exemplo:

            eyJhbGciOiJIUzI.eyJ0ZXN0ZSI6dzczNjg4OTEyfQ.kpHk_IfZGQEMoui4WO8cj
                 ⬇                   ⬇                          ⬇
               HEADER             PAYLOAD                   SIGNATURE
        
        "Esses dados pertencem a esse usuário, foram assinados com
        minha chave secreta e só são válidos até tal momento."
    """
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=float(ACCESS_TOKENS_EXPIRE_MINUTES))
    to_encode.update({'exp': expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Credenciais inválidas",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    user = db.query(User).filter(User.user_id == int(user_id)).first()
    if user is None:
        raise credentials_exception

    return user