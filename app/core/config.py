from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Face Verification Service"
    HOST: str = "0.0.0.0"
    PORT: int = 8002

    INSIGHTFACE_MODEL_NAME: str = "buffalo_l"
    INSIGHTFACE_MODEL_ROOT: str = "./models"
    INSIGHTFACE_CTX_ID: int = -1
    INSIGHTFACE_DET_SIZE: int = 640

    SIMILARITY_THRESHOLD: float = Field(default=0.6, ge=0.0, le=1.0)
    MIN_FACE_DETECTION_SCORE: float = Field(default=0.5, ge=0.0, le=1.0)
    MAX_IMAGE_BYTES: int = 5 * 1024 * 1024

    model_config = SettingsConfigDict(env_file=".env", case_sensitive=True)


settings = Settings()
