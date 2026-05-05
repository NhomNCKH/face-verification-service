from functools import lru_cache

from insightface.app import FaceAnalysis

from app.core.config import settings


@lru_cache(maxsize=1)
def get_face_model() -> FaceAnalysis:
    model = FaceAnalysis(
        name=settings.INSIGHTFACE_MODEL_NAME,
        root=settings.INSIGHTFACE_MODEL_ROOT,
        allowed_modules=["detection", "recognition"],
    )
    model.prepare(
        ctx_id=settings.INSIGHTFACE_CTX_ID,
        det_size=(settings.INSIGHTFACE_DET_SIZE, settings.INSIGHTFACE_DET_SIZE),
    )
    return model
