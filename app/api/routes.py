import base64
import binascii

from fastapi import APIRouter, File, HTTPException, UploadFile

from app.schemas.response import Base64VerifyRequest, VerifyResponse
from app.services.face_service import FaceVerificationError, verify_faces
from app.utils.image import decode_image, read_image

router = APIRouter()


@router.get("/health")
def health_check():
    return {"status": "ok"}


@router.post("/verify", response_model=VerifyResponse)
async def verify(
    official_image: UploadFile = File(...),
    webcam_image: UploadFile = File(...),
):
    try:
        official = await read_image(official_image)
        webcam = await read_image(webcam_image)
        return VerifyResponse(**verify_faces(official, webcam))
    except (FaceVerificationError, ValueError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/verify-base64", response_model=VerifyResponse)
async def verify_base64(payload: Base64VerifyRequest):
    try:
        official = decode_image(_decode_base64(payload.official_image_base64))
        webcam = decode_image(_decode_base64(payload.webcam_image_base64))
        return VerifyResponse(**verify_faces(official, webcam))
    except (FaceVerificationError, ValueError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


def _decode_base64(value: str) -> bytes:
    if "," in value:
        value = value.split(",", 1)[1]

    try:
        return base64.b64decode(value, validate=True)
    except (binascii.Error, ValueError) as exc:
        raise ValueError("Invalid base64 image") from exc
