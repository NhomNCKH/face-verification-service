from pydantic import BaseModel, Field


class FaceDiagnostics(BaseModel):
    detection_score: float
    bbox: list[float]


class VerifyResponse(BaseModel):
    verified: bool
    same_person: bool
    similarity: float
    threshold: float
    official_face: FaceDiagnostics
    webcam_face: FaceDiagnostics


class Base64VerifyRequest(BaseModel):
    official_image_base64: str = Field(..., min_length=1)
    webcam_image_base64: str = Field(..., min_length=1)
