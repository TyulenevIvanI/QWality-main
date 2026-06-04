import random

from flask_mail import Message

from app.extensions import cache, mail
from app.utils.auth import get_current_client


class PatchClientSendCodeUseCase:
    @staticmethod
    def execute():
        client = get_current_client()
        if not client:
            raise ValueError("Client not found")

        if not client.email:
            raise ValueError("Email isn't correct")

        code = str(random.randint(100000, 999999))
        cache.set(f"patch_code:{client.email}", code, timeout=300)  # 5 минут

        msg = Message(
            subject="Изменение данных аккаунта",
            recipients=[client.email],
            body=f"Ваш код подтверждения для изменения данных аккаунта: {code}"
        )
        mail.send(msg)
