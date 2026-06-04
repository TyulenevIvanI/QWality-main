from app.extensions import db
from app.models import Client, User, Payment, License, Camera, Product, Defect, Inspection


class ClientRepository:
    @staticmethod
    def get_by_id(client_id: int) -> Client | None:
        return Client.query.get(client_id)

    @staticmethod
    def get_by_email(email: str) -> Client | None:
        return Client.query.filter_by(email=email).first()

    @staticmethod
    def create(email: str, tin: str, type_: str, conf_threshold: float = 0.25) -> Client:
        client = Client(email=email, tin=tin, type=type_, conf_threshold=conf_threshold)
        db.session.add(client)
        db.session.commit()
        return client

    @staticmethod
    def get_by_tin(tin: str) -> Client | None:
        return Client.query.filter_by(tin=tin).first()

    @staticmethod
    def update_conf_threshold(client_id: int, new_threshold: float) -> Client:
        client = ClientRepository.get_by_id(client_id)
        if not client:
            raise ValueError("Client not found")
        client.conf_threshold = new_threshold
        db.session.commit()
        return client

    @staticmethod
    def update_email(client_id: int, new_email: str) -> Client:
        client = ClientRepository.get_by_id(client_id)
        if not client:
            raise ValueError("Client not found")
        client.email = new_email
        db.session.commit()
        return client

    @staticmethod
    def update_tin(client_id: int, new_tin: str) -> Client:
        client = ClientRepository.get_by_id(client_id)
        if not client:
            raise ValueError("Client not found")
        client.tin = new_tin
        db.session.commit()
        return client

    @staticmethod
    def drop_by_client(client_id: int) -> None:
        client = ClientRepository.get_by_id(client_id)
        if not client:
            raise ValueError("Client not found")

        # Явное удаление связанных записей
        # 1. Удаляем пользователей (User)
        User.query.filter_by(client_id=client_id).delete()

        # 2. Удаляем платежи (Payment)
        Payment.query.filter_by(client_id=client_id).delete()

        # 3. Удаляем лицензии (License)
        License.query.filter_by(client_id=client_id).delete()

        # 4. Получаем ID всех камер клиента
        camera_ids = [camera.id for camera in Camera.query.filter_by(client_id=client_id).all()]
        if camera_ids:
            # 5. Получаем ID всех продуктов, связанных с камерами
            product_ids = [product.id for product in Product.query.filter(Product.camera_id.in_(camera_ids)).all()]
            if product_ids:
                # 6. Удаляем дефекты (Defect), связанные с инспекциями
                inspection_ids = [inspection.id for inspection in
                                  Inspection.query.filter(Inspection.product_id.in_(product_ids)).all()]
                if inspection_ids:
                    Defect.query.filter(Defect.inspection_id.in_(inspection_ids)).delete()

                # 7. Удаляем инспекции (Inspection), связанные с продуктами
                Inspection.query.filter(Inspection.product_id.in_(product_ids)).delete()

            # 8. Удаляем продукты (Product)
            Product.query.filter(Product.camera_id.in_(camera_ids)).delete()

            # 9. Удаляем камеры (Camera)
            Camera.query.filter_by(client_id=client_id).delete()

        # 10. Удаляем самого клиента (Client)
        db.session.delete(client)
        db.session.commit()

    @staticmethod
    def delete(client_id: int):
        client = ClientRepository.get_by_id(client_id)
        if client:
            db.session.delete(client)
            db.session.commit()
