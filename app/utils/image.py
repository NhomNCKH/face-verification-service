import cv2
import numpy as np
from fastapi import UploadFile

from app.core.config import settings


def decode_image(content: bytes) -> np.ndarray:
    if not content:
        raise ValueError("Image file is empty")

    if len(content) > settings.MAX_IMAGE_BYTES:
        raise ValueError(f"Image file is larger than {settings.MAX_IMAGE_BYTES} bytes")

    image_array = np.frombuffer(content, np.uint8)
    image = cv2.imdecode(image_array, cv2.IMREAD_COLOR)

    if image is None:
        raise ValueError("Invalid image file")

    return image


async def read_image(file: UploadFile) -> np.ndarray:
    content = await file.read()
    return decode_image(content)

    if image is None:
        raise ValueError("Invalid image file")

    return image
