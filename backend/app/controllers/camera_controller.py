from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required

from app.repositories.camera_repository import CameraRepository
from app.schemas.camera.camera_create_dto import CameraCreateDTO
from app.schemas.camera.camera_update_dto import CameraUpdateDTO
from app.schemas.camera.permanently_delete_camera_in_range import PermanentlyDeleteCameraInRangeDTO
from app.usecases.camera.add_camera_usecase import AddCameraUseCase
from app.usecases.camera.delete_camera_usecase import DeleteCameraUseCase
from app.usecases.camera.get_camera_usecase import GetCameraUseCase
from app.usecases.camera.get_cameras_usecase import GetCamerasUseCase
from app.usecases.camera.permanently_delete_all_cameras_in_trash_usecase import \
    PermanentlyDeleteAllCamerasInTrashUseCase
from app.usecases.camera.permanently_delete_camera_in_range_usecase import PermanentlyDeleteCameraInRangeUseCase
from app.usecases.camera.permanently_delete_camera_usecase import PermanentlyDeleteCameraUseCase
from app.usecases.camera.restore_camera_usecase import RestoreCameraUseCase
from app.usecases.camera.soft_delete_all_in_camera_usecase import SoftDeleteAllInCameraUseCase
from app.usecases.camera.update_camera_usecase import UpdateCameraUseCase
from app.utils.license_limits import license_limited
from app.utils.role_required import role_required

camera_bp = Blueprint("cameras", __name__, url_prefix="/cameras")


@camera_bp.route("/", methods=["POST"])
@jwt_required()
@role_required("owner", "admin", "moderator")
@license_limited("add_camera")
def add_camera():
    try:
        data = CameraCreateDTO(**request.json)
        camera = AddCameraUseCase.execute(data)
        return jsonify({
            "id": camera.id,
            "name": camera.name,
            "status": camera.status
        }), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@camera_bp.route("/", methods=["GET"])
@jwt_required()
def get_cameras():
    try:
        return GetCamerasUseCase.execute(), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@camera_bp.route("/<int:camera_id>", methods=["GET"])
@jwt_required()
def get_camera(camera_id):
    try:
        answer = GetCameraUseCase.execute(camera_id)
        return answer, 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@camera_bp.route("/<int:camera_id>", methods=["PATCH"])
@jwt_required()
@role_required("owner", "admin", "moderator")
def update_camera(camera_id):
    try:
        data = CameraUpdateDTO(**request.json)
        answer = UpdateCameraUseCase.execute(camera_id, data)

        return jsonify({"message": str(answer)}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@camera_bp.route("/<int:camera_id>/soft", methods=["DELETE"])
@jwt_required()
@role_required("owner", "admin", "moderator")
def soft_delete_camera(camera_id):
    try:
        camera = DeleteCameraUseCase.execute(camera_id)
        return jsonify({
            "message": f"Camera {camera.id} has been moved to trash.",
            "deleted_at": camera.deleted_at.isoformat()
        }), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except PermissionError as e:
        return jsonify({"error": str(e)}), 403
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@camera_bp.route("/<int:camera_id>/permanently", methods=["DELETE"])
@jwt_required()
@role_required("owner", "admin", "moderator")
def permanently_delete_camera(camera_id):
    try:
        message = PermanentlyDeleteCameraUseCase.execute(camera_id)
        return jsonify({"message": message}), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except PermissionError as e:
        return jsonify({"error": str(e)}), 403
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@camera_bp.route("/permanently/range", methods=["DELETE"])
@jwt_required()
@role_required("owner", "admin", "moderator")
def permanently_delete_camera_in_range():
    try:
        data = PermanentlyDeleteCameraInRangeDTO(**request.json)
        ans = PermanentlyDeleteCameraInRangeUseCase.execute(data)
        return jsonify({
            "message": f"Cameras and all its related data have been permanently deleted.",
            "ids": ans
        }), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except PermissionError as e:
        return jsonify({"error": str(e)}), 403
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@camera_bp.route("/permanently/all", methods=["DELETE"])
@jwt_required()
@role_required("owner", "admin", "moderator")
def clean_camera_the_thrash():
    try:
        PermanentlyDeleteAllCamerasInTrashUseCase.execute()
        return jsonify({
            "message": f"All the cameras has been deleted from the thrash."
        }), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except PermissionError as e:
        return jsonify({"error": str(e)}), 403
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@camera_bp.route("/<int:camera_id>/soft-clean", methods=["POST"])
@jwt_required()
@role_required("owner", "admin", "moderator")
def soft_clean_camera(camera_id):
    try:
        ans = SoftDeleteAllInCameraUseCase.execute(camera_id)
        return jsonify({
            "message": f"Defects in camera with id{camera_id} have been moved to trash.",
            "defects_ids": ans
        }), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except PermissionError as e:
        return jsonify({"error": str(e)}), 403
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@camera_bp.route("/<int:camera_id>/restore", methods=["PATCH"])
@jwt_required()
@role_required("owner", "admin", "moderator")
def restore_camera(camera_id):
    try:
        message = RestoreCameraUseCase.execute(camera_id)
        return jsonify({"message": message}), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except PermissionError as e:
        return jsonify({"error": str(e)}), 403
    except Exception as e:
        return jsonify({"error": str(e)}), 500
