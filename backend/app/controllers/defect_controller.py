from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from app.repositories.camera_repository import CameraRepository
from app.repositories.defect_repository import DefectRepository
from app.schemas.defect.permanently_delete_defects_in_range import PermanentlyDeleteDefectsInRangeDTO
from app.usecases.defect.permanently_delete_all_defects_in_trash_usecase import \
    PermanentlyDeleteAllDefectsInTrashUseCase
from app.usecases.defect.permanently_delete_defect_usecase import PermanentlyDeleteDefectUseCase
from app.usecases.defect.permanently_delete_defects_in_range_usecase import PermanentlyDeleteDefectsInRangeUseCase
from app.usecases.defect.restore_defect_usecase import RestoreDefectUseCase
from app.usecases.defect.soft_delete_defect_usecase import SoftDeleteDefectUseCase
from app.utils.auth import get_current_client
from app.utils.role_required import role_required
from app.utils.serialize_defect import serialize_defect_with_product_and_inspection

defect_bp = Blueprint("defect", __name__, url_prefix="/defects")


@defect_bp.route("/", methods=["GET"])
@jwt_required()
def get_all_defects():
    client = get_current_client()

    cameras = CameraRepository.get_all_by_client_id(client.id)
    cameras_defects = []
    for cam in cameras:
        defects = DefectRepository.get_all_with_inspections_and_products_by_camera_id_and_client_id(
            client_id=client.id,
            camera_id=cam.id
        )
        serialized_defects = [serialize_defect_with_product_and_inspection(d) for d in defects]

        cameras_defects.append({
            "camera_id": cam.id,
            "defects": serialized_defects
        })

    return jsonify(cameras_defects), 200


@defect_bp.route("/camera/<int:camera_id>", methods=["GET"])
@jwt_required()
def get_camera_defects(camera_id):
    client = get_current_client()

    defects = DefectRepository.get_all_with_inspections_and_products_by_camera_id_and_client_id(
        client_id=client.id,
        camera_id=camera_id
    )
    return jsonify([serialize_defect_with_product_and_inspection(d) for d in defects]), 200


@defect_bp.route("/<int:defect_id>/soft", methods=["DELETE"])
@jwt_required()
@role_required("owner", "admin", "moderator")
def soft_delete_defect(defect_id):
    try:
        response = SoftDeleteDefectUseCase.execute(defect_id)
        return response, 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except PermissionError as e:
        return jsonify({"error": str(e)}), 403
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@defect_bp.route("/<int:defect_id>/permanently", methods=["DELETE"])
@jwt_required()
@role_required("owner", "admin", "moderator")
def permanently_delete_defect(defect_id):
    try:
        message = PermanentlyDeleteDefectUseCase.execute(defect_id)
        return jsonify({"message": message}), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except PermissionError as e:
        return jsonify({"error": str(e)}), 403
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@defect_bp.route("/permanently/range", methods=["DELETE"])
@jwt_required()
@role_required("owner", "admin", "moderator")
def permanently_delete_defects_in_range():
    try:
        data = PermanentlyDeleteDefectsInRangeDTO(**request.json)
        ids = PermanentlyDeleteDefectsInRangeUseCase.execute(data)
        return jsonify({
            "message": f"Defects in range has been permanently deleted.",
            "ids": ids
        }), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except PermissionError as e:
        return jsonify({"error": str(e)}), 403
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@defect_bp.route("/permanently/all", methods=["DELETE"])
@jwt_required()
@role_required("owner", "admin", "moderator")
def clean_camera_the_thrash():
    try:
        PermanentlyDeleteAllDefectsInTrashUseCase.execute()
        return jsonify({
            "message": f"All the defects has been deleted from the thrash."
        }), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except PermissionError as e:
        return jsonify({"error": str(e)}), 403
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@defect_bp.route("/<int:defect_id>/restore", methods=["PATCH"])
@jwt_required()
@role_required("owner", "admin", "moderator")
def restore_defect(defect_id):
    try:
        message = RestoreDefectUseCase.execute(defect_id)
        return jsonify({"message": message}), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except PermissionError as e:
        return jsonify({"error": str(e)}), 403
    except Exception as e:
        return jsonify({"error": str(e)}), 500
