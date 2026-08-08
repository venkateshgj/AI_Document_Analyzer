import easyocr
from PIL import Image
import io
import numpy as np


class OCRService:

    def __init__(self):
        # English OCR model
        self.reader = easyocr.Reader(['en'], gpu=False)

    def extract_text(self, image_bytes: bytes) -> str:

        # Load image with PIL
        image = Image.open(io.BytesIO(image_bytes)).convert("RGB")

        # Convert to numpy array
        image_np = np.array(image)

        # Run OCR
        results = self.reader.readtext(image_np)

        print("OCR results:", results)

        extracted_text = [
            result[1].strip()
            for result in results
            if result[1].strip()
        ]

        return "\n".join(extracted_text)


ocr_service = OCRService()