# Face Verification Service

FastAPI service for exam identity verification using InsightFace.

Use this service to compare:

- `official_image`: the candidate's official exam registration image
- `webcam_image`: a captured webcam frame during the exam

The service returns whether both images appear to be the same person based on face embeddings and cosine similarity.

## Project Structure

```text
face-verification-service/
├── app/
│   ├── main.py
│   ├── core/
│   │   ├── config.py
│   │   └── model_loader.py
│   ├── services/
│   │   └── face_service.py
│   ├── api/
│   │   └── routes.py
│   ├── utils/
│   │   ├── image.py
│   │   └── similarity.py
│   └── schemas/
│       └── response.py
├── models/
├── tests/
├── requirements.txt
├── Dockerfile
└── README.md
```

## Environment

Copy `.env.example` to `.env` and tune the threshold if needed.

```bash
SIMILARITY_THRESHOLD=0.6
MIN_FACE_DETECTION_SCORE=0.5
```

For production exams, calibrate `SIMILARITY_THRESHOLD` with your own registration and webcam samples. Start around `0.6`, then adjust based on false accept and false reject rates.

## Run Locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8002 --reload
```

InsightFace downloads model files into `models/` on first run.

## Run With Docker

```bash
docker compose up --build
```

Service URL:

```text
http://localhost:8002
```

## API

Health check:

```http
GET /api/health
```

Verify with multipart images:

```http
POST /api/verify
Content-Type: multipart/form-data

official_image=<file>
webcam_image=<file>
```

Verify with base64 images:

```http
POST /api/verify-base64
Content-Type: application/json

{
  "official_image_base64": "...",
  "webcam_image_base64": "..."
}
```

Example response:

```json
{
  "verified": true,
  "same_person": true,
  "similarity": 0.72,
  "threshold": 0.6,
  "official_face": {
    "detection_score": 0.98,
    "bbox": [120.0, 80.0, 280.0, 260.0]
  },
  "webcam_face": {
    "detection_score": 0.96,
    "bbox": [100.0, 70.0, 260.0, 250.0]
  }
}
```

The request fails with `400` when an image has no face, multiple valid faces, an invalid file, or a low detection score.

## Anti-Cheating Integration

Recommended flow:

1. `yolo-service` analyzes webcam frames for proctoring violations such as multiple people, phone usage, leaving frame, face occlusion, and looking away.
2. `face-verification-service` verifies identity by comparing the official registration image with a captured webcam frame.
3. Your main backend combines both signals:
   - block or warn when YOLO violations exceed your policy
   - block or require manual review when `verified=false`
   - store `similarity`, `threshold`, and face diagnostics for audit logs

In a live exam, do face verification at important moments instead of every frame: exam start, random checkpoints, reconnect events, and suspicious YOLO events.
