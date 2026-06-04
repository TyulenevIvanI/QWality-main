from datetime import datetime

from flask import jsonify

from app.repositories.camera_repository import CameraRepository
from app.repositories.inspection_repository import InspectionRepository
from app.usecases.camera.get_camera_usecase import GetCameraUseCase
from app.utils.auth import get_current_client


class GetCamerasUseCase:
    @staticmethod
    def execute():
        cameras = CameraRepository.get_all_by_client_id(
            client_id=get_current_client().id
        )

        ans = []
        for camera in cameras:
            last_inspection = InspectionRepository.get_last_by_camera(camera_id=camera.id)

            if last_inspection:
                uptime = GetCameraUseCase.compute_uptime(
                    uptime_seconds=int((datetime.utcnow() - last_inspection.inspected_at).total_seconds())
                )
            else:
                uptime = GetCameraUseCase.compute_uptime(0)

            max_defects = GetCameraUseCase.compute_max_defects(camera_id=camera.id)
            percent = GetCameraUseCase.compute_percent(camera_id=camera.id)

            ans.append({
                "id": camera.id,
                "name": camera.name,
                "camera_url": camera.camera_url,
                "status": camera.status,
                "created_at": camera.created_at.isoformat(),
                "deleted_at": camera.deleted_at.isoformat() if camera.deleted_at else None,
                "uptime": uptime,
                "max_defects": max_defects,
                "percent": percent
            })
        return jsonify(ans)
