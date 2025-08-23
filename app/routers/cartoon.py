from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import Response
from PIL import Image
import io

from app.config import settings
from app.services.cartoon_gan_core import safe_resize_if_needed, pil_to_bytes
from app.services.cartoon_gan_ts import CartoonGANTS

router = APIRouter()

try:
    model = CartoonGANTS(model_path=settings.MODEL_PATH, device=settings.DEVICE)
except Exception as e:
    model = None
    _load_error = e
    
@router.get("/health")
async def health():
    if model is None:
        return {"status": "degraded", "detail": str(_load_error)}
    return {"status": "ok", "device": str(model.device)}

@router.post("/cartoonize")
async def cartoonize(file: UploadFile = File(...)):
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Invalid image file. Please upload an image.")
    
    data = await file.read()
    try:
        img = Image.open(io.BytesIO(data)).convert("RGB")
    except Exception:
        raise HTTPException(status_code=400, detail="Corrupted image or unsupported format")
    
    img = safe_resize_if_needed(img, settings.MAX_PIXELS)
    out_img = model(img)
    
    out_bytes = pil_to_bytes(out_img, settings.OUTPUT_FORMAT)
    media = f"image/{settings.OUTPUT_FORMAT.lower()}"
    return Response(content=out_bytes, media_type=media)