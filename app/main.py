from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routers import cartoon
from app.utils.logging import setup_logging

logger = setup_logging()

app = FastAPI(title="Cartoon GAN API", version="1.0.0")

allow_origins = [o.strip() for o in settings.CORS_ALLOW_ORIGINS.split(",") if o.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=allow_origins if allow_origins else ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(cartoon.router, prefix="/api", tags=["cartoon"])

@app.get("/")
async def root():
    return {"name": "Cartoon GAN API", "status": "ready", "version": "1.0.0"}