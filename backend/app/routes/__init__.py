from app.controllers.auth_controller import auth_bp
from app.controllers.camera_controller import camera_bp
from app.controllers.client_controller import clients_bp
from app.controllers.defect_controller import defect_bp
from app.controllers.inspection_controller import inspection_bp
from app.controllers.license_controller import licenses_bp
from app.controllers.user_controller import user_bp
from app.controllers.export_controller import export_bp
from app.controllers.minio_proxy_controller import proxy_bp


def register_routes(app):
    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(licenses_bp)
    app.register_blueprint(clients_bp)
    app.register_blueprint(camera_bp)
    app.register_blueprint(defect_bp)
    app.register_blueprint(inspection_bp)
    app.register_blueprint(export_bp)
    app.register_blueprint(proxy_bp)
