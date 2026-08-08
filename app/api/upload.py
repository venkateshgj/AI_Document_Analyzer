from fastapi import APIRouter, File, UploadFile

from app.services.document_service import document_service
from app.services.ocr_service import ocr_service

router = APIRouter(
    prefix="/upload",
    tags=["Upload"]
)


@router.post("")
async def upload(file: UploadFile = File(...)):
    return await document_service.process_upload(file)

@router.post("/ocr-test")
async def ocr_test(file: UploadFile = File(...)):

    image_bytes = await file.read()
    print(f"Received file: {file.filename}, size: {len(image_bytes)} bytes")

    text = ocr_service.extract_text(image_bytes)

    return {
        "text": text
    }