from datetime import datetime

from flask import jsonify

from app.repositories.camera_repository import CameraRepository
from app.repositories.defect_repository import DefectRepository
from app.repositories.inspection_repository import InspectionRepository


class GetCameraUseCase:
    @staticmethod
    def compute_uptime(uptime_seconds: int) -> str:
        if uptime_seconds <= 0:
            return "0д 0ч 0м"
        days = uptime_seconds // (24 * 3600)
        hours = (uptime_seconds % (24 * 3600)) // 3600
        minutes = (uptime_seconds % 3600) // 60
        return f"{days}д {hours}ч {minutes}м"

    @staticmethod
    def compute_max_defects(camera_id: int) -> int:
        total_inspections = len(InspectionRepository.get_all_by_camera(camera_id=camera_id))
        return total_inspections * 60

    @staticmethod
    def compute_percent(camera_id: int) -> int:
        total_defects = len(DefectRepository.get_all_undeleted_by_camera(camera_id=camera_id))
        total_inspections = len(InspectionRepository.get_all_by_camera(camera_id=camera_id))

        if total_inspections == 0:
            return 0
        return int((total_defects / (total_inspections * 60)) * 100)

    @staticmethod
    def execute(camera_id: int):
        cam = CameraRepository.get_by_id(camera_id=camera_id)

        if not cam:
            raise ValueError("Camera not found")

        last_inspection = InspectionRepository.get_last_by_camera(camera_id=camera_id)

        if last_inspection:
            uptime = GetCameraUseCase.compute_uptime(
                uptime_seconds=int((datetime.utcnow() - last_inspection.inspected_at).total_seconds())
            )
        else:
            uptime = GetCameraUseCase.compute_uptime(0)
        max_defects = GetCameraUseCase.compute_max_defects(camera_id=camera_id)
        percent = GetCameraUseCase.compute_percent(camera_id=camera_id)
        return jsonify(
            {
                "id": cam.id,
                "name": cam.name,
                "camera_url": cam.camera_url,
                "status": cam.status,
                "created_at": cam.created_at.isoformat(),
                "deleted_at": cam.deleted_at.isoformat() if cam.deleted_at else None,
                "uptime": uptime,
                "max_defects": max_defects,
                "percent": percent
            }
        )
