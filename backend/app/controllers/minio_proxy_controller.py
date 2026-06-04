from flask import Blueprint, send_file, abort
from app.extensions import minio
import io

proxy_bp = Blueprint("minioproxy", __name__, url_prefix="/minioproxy")


@proxy_bp.route('/<path:object_name>')
def minio_proxy(object_name):
    file_data = minio.download_file(f'http://{minio.endpoint}/{minio.bucket}/{object_name}')
    img_byte_arr = io.BytesIO()
    file_data.save(img_byte_arr, format='JPEG')
    img_byte_arr.seek(0)
    return send_file(img_byte_arr, mimetype='image/jpeg')
