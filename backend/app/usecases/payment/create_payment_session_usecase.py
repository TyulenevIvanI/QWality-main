import uuid

from flask import jsonify

from app.extensions import freekassa
from app.repositories.payment_repository import PaymentRepository
from app.repositories.tariff_repository import TariffRepository
from app.utils.auth import get_current_user, get_current_client


class CreatePaymentSessionUseCase:
    @staticmethod
    def execute(tariff_id: int):
        user = get_current_user()
        if user.role != "owner":
            raise PermissionError("Only owner can initiate payments.")

        tariff = TariffRepository.get_by_id(tariff_id=tariff_id)
        if not tariff:
            raise ValueError("Tariff not found.")

        # Генерируем уникальный ID для платежа
        payment_uid = str(uuid.uuid4())

        # Создаем запись о платеже в БД
        payment = PaymentRepository.create(
            client_id=user.client_id,
            tariff_id=tariff.id,
            payment_uid=payment_uid,
            amount=tariff.price
        )

        client = get_current_client()
        # Создаем ссылку на оплату
        # url, params = freekassa.create_payment_url(
        #     amount=tariff.price,
        #     email=client.email
        # )
        response = freekassa.create_payment_url(
            amount=tariff.price,
            email=client.email
        )

        # return {
        #     "payment_url": url,
        #     "params": jsonify(params)
        # }

        return {
            # "payment_url": url,
            # "params": jsonify(params)
            "answer": response
        }
