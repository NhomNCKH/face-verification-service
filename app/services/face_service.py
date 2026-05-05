import numpy as np

from app.core.config import settings
from app.core.model_loader import get_face_model
from app.utils.similarity import cosine_similarity


class FaceVerificationError(ValueError):
    pass


def _validate_single_face(faces: list, image_label: str):
    if not faces:
        raise FaceVerificationError(f"{image_label} does not contain a detectable face")

    valid_faces = [
        face for face in faces
        if float(getattr(face, "det_score", 0.0)) >= settings.MIN_FACE_DETECTION_SCORE
    ]

    if not valid_faces:
        raise FaceVerificationError(
            f"{image_label} face detection score is below {settings.MIN_FACE_DETECTION_SCORE}"
        )

    if len(valid_faces) > 1:
        raise FaceVerificationError(f"{image_label} must contain exactly one face")

    return valid_faces[0]


def get_face_embedding(image: np.ndarray, image_label: str) -> tuple[np.ndarray, dict]:
    model = get_face_model()
    faces = model.get(image)
    face = _validate_single_face(faces, image_label)

    embedding = np.asarray(face.embedding, dtype=np.float32)
    norm = np.linalg.norm(embedding)
    if norm == 0:
        raise FaceVerificationError(f"{image_label} face embedding is invalid")

    bbox = [float(value) for value in face.bbox.tolist()]
    diagnostics = {
        "detection_score": float(face.det_score),
        "bbox": bbox,
    }

    return embedding / norm, diagnostics


def verify_faces(official_image: np.ndarray, webcam_image: np.ndarray) -> dict:
    embedding_a, official_face = get_face_embedding(official_image, "official_image")
    embedding_b, webcam_face = get_face_embedding(webcam_image, "webcam_image")
    score = cosine_similarity(embedding_a, embedding_b)
    verified = score >= settings.SIMILARITY_THRESHOLD

    return {
        "verified": verified,
        "same_person": verified,
        "similarity": score,
        "threshold": settings.SIMILARITY_THRESHOLD,
        "official_face": official_face,
        "webcam_face": webcam_face,
    }
