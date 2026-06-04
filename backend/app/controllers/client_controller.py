from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required

from app.schemas.client.change_client_nn_sensivity import ChangeClientNnSensivity
from app.schemas.client.client_register_dto import ClientRegisterDTO
from app.schemas.client.confirm_client_update_dto import PatchClientConfirmDTO
from app.schemas.client.delete_client_confirm_dto import DeleteClientConfirmDTO
from app.usecases.client.change_client_sensivity_usecase import ChangeClientNnSensivityUseCase
from app.usecases.client.delete_client_confirm_usecase import DeleteClientConfirmUseCase
from app.usecases.client.delete_client_send_code_usecase import DeleteClientSendCodeUseCase
from app.usecases.client.get_client_sensivity_usecase import GetClientNnSensivityUseCase
from app.usecases.client.patch_client_confirm_usecase import PatchClientConfirmUseCase
from app.usecases.client.patch_client_send_code_usecase import PatchClientSendCodeUseCase
from app.usecases.client.register_client_usecase import RegisterClientUseCase
from app.utils.role_required import role_required

clients_bp = Blueprint("clients", __name__, url_prefix="/clients")


@clients_bp.route("/", methods=["POST"])
def register_client():
    try:
        data = ClientRegisterDTO(**request.json)
        RegisterClientUseCase.execute(data)
        return jsonify({"message": "Клиент зарегистрирован"}), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 409
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@clients_bp.route("/update/send-code", methods=["POST"])
@jwt_required()
@role_required("owner")
def patch_client_send_code():
    try:
        PatchClientSendCodeUseCase.execute()
        return jsonify({f"message": "Код отправлен на почту"}), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 409
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@clients_bp.route("/update/confirm", methods=["POST"])
@jwt_required()
@role_required("owner")
def patch_client_confirm():
    try:
        data = PatchClientConfirmDTO(**request.json)
        PatchClientConfirmUseCase.execute(data)
        return jsonify({f"message": "Аккаунт успешно удалён"}), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 409
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@clients_bp.route("/send-code", methods=["DELETE"])
@jwt_required()
@role_required("owner")
def delete_client_send_code():
    try:
        DeleteClientSendCodeUseCase.execute()
        return jsonify({f"message": "Код отправлен на почту"}), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 409
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@clients_bp.route("/confirm", methods=["DELETE"])
@jwt_required()
@role_required("owner")
def delete_client_confirm():
    try:
        data = DeleteClientConfirmDTO(**request.json)
        DeleteClientConfirmUseCase.execute(data)
        return jsonify({f"message": "Аккаунт успешно удалён"}), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 409
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@clients_bp.route("/sensivity", methods=["GET"])
@jwt_required()
@role_required("owner", "admin")
def get_conf_threshold():
    try:
        sensivity = GetClientNnSensivityUseCase.execute()
        return jsonify({f"sensitivity": sensivity}), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 409
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@clients_bp.route("/sensivity", methods=["PATCH"])
@jwt_required()
@role_required("owner", "admin")
def update_conf_threshold():
    try:
        data = ChangeClientNnSensivity(**request.json)
        ChangeClientNnSensivityUseCase.execute(data)
        return jsonify({"message": "Чувствительность успешно изменена"}), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 409
    except Exception as e:
        return jsonify({"error": str(e)}), 400
