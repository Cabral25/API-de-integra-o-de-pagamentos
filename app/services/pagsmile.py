import os
import time
import json
import hmac
import hashlib
import secrets

import httpx


PAGSMILE_URL = "https://gateway.smile.one/api/v2/create"


def generate_signature(body: str):
    """
        Gera os cabeçalhos de autenticação exigidos
        pela Pagsmile.
    """
    timestamp = str(int(time.time()))
    # Retorna uma string aleatória em hexadecimal
    nonce = secrets.token_hex(16)

    message = f"{timestamp}\n{nonce}\n{body}"

    signature = hmac.new(
        os.getenv("PAGSMILE_APP_SECRET").encode(),
        message.encode(),
        hashlib.sha256
    ).hexdigest()

    headers = {
        "Content-Type": "application/json",
        "X-App-Id": os.getenv("PAGSMILE_APP_ID"),
        "X-Timestamp": timestamp,
        "X-Nonce": nonce,
        "X-Signature": signature
    }

    return headers


async def create_payment(payload: dict):
    """"
        Transforma os dados em JSON, assina esse JSON
        e envia a requisição.
    """
    # Converte o dicionário recebido pela função em uma string formatada como JSON
    body = json.dumps(
        payload,
        ensure_ascii=False,
        separators=(",", ":")
    )

    headers = generate_signature(body)

    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.post(
            PAGSMILE_URL,
            content=body.encode("utf-8"),
            headers=headers
        )

    response.raise_for_status()

    # Devolve a resposta da Pagsmile como um dicionário python
    return response.json()