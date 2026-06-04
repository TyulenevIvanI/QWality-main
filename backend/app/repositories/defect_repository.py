from datetime import date, datetime

from sqlalchemy import desc

from app.extensions import db
from app.models import Defect, Inspection, Product
from app.utils.auth import get_current_client


class DefectRepository:
    @staticmethod
    def get_by_id(defect_id: int) -> Defect | None:
        return Defect.query.get(defect_id)

    @staticmethod
    def get_all_by_inspection(inspection_id: int) -> list[Defect]:
        return Defect.query.filter_by(inspection_id=inspection_id).all()

    @staticmethod
    def get_all_with_inspections_and_products_by_camera_id_and_client_id(client_id: int, camera_id: int):
        return (
            Defect.query
            .join(Inspection)
            .join(Product)
            .filter(
                Inspection.client_id == client_id,
                Product.camera_id == camera_id
            )
            .order_by(desc(Inspection.inspected_at))
            .all()
        )

    @staticmethod
    def get_all_deleted_by_client_id(client_id: int) -> list[Defect]:
        return (
            Defect.query
            .join(Inspection)
            .filter(Inspection.client_id == client_id, Defect.status == "deleted")
            .order_by(desc(Inspection.inspected_at))
            .all()
        )

    @staticmethod
    def get_all_by_camera(camera_id: int) -> list[Defect]:
        client = get_current_client()
        if not client:
            raise ValueError("Клиент не аутентифицирован")

        return (
            Defect.query
            .join(Inspection)
            .join(Product)
            .filter(
                Inspection.client_id == client.id,
                Product.camera_id == camera_id
            )
            .order_by(desc(Inspection.inspected_at))
            .all()
        )

    @staticmethod
    def get_all_undeleted_by_camera(camera_id: int) -> list[Defect]:
        client = get_current_client()
        if not client:
            raise ValueError("Клиент не аутентифицирован")

        return (
            Defect.query
            .join(Inspection)
            .join(Product)
            .filter(
                Inspection.client_id == client.id,
                Product.camera_id == camera_id,
                Defect.status != "deleted"
            )
            .order_by(desc(Inspection.inspected_at))
            .all()
        )

    @staticmethod
    def create(
            inspection_id: int,
            label: str,
            confidence: float,
            x: float,
            y: float,
            width: float,
            height: float
    ) -> Defect:
        defect = Defect(
            inspection_id=inspection_id,
            label=label,
            confidence=confidence,
            x=x,
            y=y,
            width=width,
            height=height
        )
        db.session.add(defect)
        db.session.commit()
        return defect

    @staticmethod
    def update(defect_id: int, **kwargs) -> Defect | None:
        defect = DefectRepository.get_by_id(defect_id)
        if not defect:
            # raise ValueError("Defect not found")
            return None

        allowed_fields = {"label", "confidence", "x", "y", "width", "height", "status", "deleted_at"}
        for key, value in kwargs.items():
            if key in allowed_fields:
                setattr(defect, key, value)
            else:
                print(f"Warning: Field '{key}' is not allowed for update in DefectRepository.")

        db.session.commit()
        return defect

    @staticmethod
    def delete(defect_id: int):
        defect = DefectRepository.get_by_id(defect_id)
        if defect:
            db.session.delete(defect)
            db.session.commit()

    @staticmethod
    def delete_in_range(start_date: datetime, end_date: datetime):
        client = get_current_client()
        if not client:
            raise ValueError("Клиент не аутентифицирован")

        defects = (
            Defect.query
            .join(Inspection)
            .join(Product)
            .filter(
                Inspection.client_id == client.id,
                Defect.deleted_at >= start_date,
                Defect.deleted_at <= end_date,
            )
            .all()
        )

        ids = []
        for defect in defects:
            ids.append(defect.id)
            db.session.delete(defect)

        db.session.commit()
        return ids
