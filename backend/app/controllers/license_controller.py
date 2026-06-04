from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from app.schemas.license.camera_license_dto import CreateLicenseDTO
from app.usecases.license.add_license_usecase import CreateLicenseUseCase
from app.usecases.license.get_last_license_usecase import GetLastLicenseUseCase
from app.utils.role_required import role_required

licenses_bp = Blueprint("licenses", __name__, url_prefix="/licenses")


@licenses_bp.route("/", methods=["POST"])
@jwt_required()
@role_required("owner")
def add_license():
    try:
        data = CreateLicenseDTO(**request.json)
        response = CreateLicenseUseCase.execute(data)
        return jsonify({
            "RUSSIA": "ZZZ VVV RUSSIA VVV ZZZ"
        })
    except PermissionError as e:
        return jsonify({"error": str(e)}), 403
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@licenses_bp.route("/", methods=["GET"])
@jwt_required()
def get_last_license():
    try:
        license = GetLastLicenseUseCase.execute()
        return jsonify({
            "id": license.id,
            "tariff_id": license.tariff_id,
            "payment_id": license.payment_id,
            "activated_at": license.activated_at,
            "status": license.status
        })
    except PermissionError as e:
        return jsonify({"error": str(e)}), 403
    except ValueError as e:
        return jsonify({"error": str(e)}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 400
