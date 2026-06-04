from app.ai.inference import run_inference
from app.extensions import minio
from app.repositories.defect_repository import DefectRepository
from app.repositories.inspection_repository import InspectionRepository
from app.repositories.product_repository import ProductRepository
from app.schemas.inspection.inspect_product_dto import InspectProductDTO
from app.utils.auth import get_current_client
from flask import current_app
from app.utils.activity_logger import log_activity


class InspectProductUseCase:
    @staticmethod
    def execute(dto: InspectProductDTO):
        image_url = minio.upload_file(dto.image.stream, dto.image.filename)

        image = minio.download_file(image_url)

        client = get_current_client()
        ai_result = run_inference(image=image, conf_threshold=client.conf_threshold)

        image_url_annotated = minio.upload_file(ai_result.image, 'annotated.jpg')
        object_name = image_url_annotated.split(f"/{minio.bucket}/")[1]
        image_url = f'https://api.qwality.space/minioproxy/{object_name}'

        result = "defective" if ai_result.defects else "intact"

        product = ProductRepository.create(
            batch_number=dto.batch_number,
            camera_id=dto.camera_id,
            image_url=image_url
        )

        inspection = InspectionRepository.create(
            product_id=product.id,
            client_id=get_current_client().id,
            result=result
        )

        for defect in ai_result.defects:
            DefectRepository.create(
                inspection_id=inspection.id,
                label=defect["label"],
                confidence=defect["confidence"],
                x=defect["bbox"][0],
                y=defect["bbox"][1],
                width=defect["bbox"][2],
                height=defect["bbox"][3]
            )

        log_activity(f"Проведена инспекция на камере ID {dto.camera_id}", details=f"Найдено {len(ai_result.defects)} дефектов, подробное изображение инспекции {image_url}")

        return inspection, product, ai_result, image_url
