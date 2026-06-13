from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
import uvicorn

from color_extractor import extract_dominant_color
from color_utils import rgb_to_color_name, get_color_hex
from styling_rules import get_outfit_verdict

app = FastAPI(title="AI Outfit Checker API", version="1.0.0")

# CORS for all origins (dev + production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve frontend
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
async def root():
    from fastapi.responses import FileResponse
    return FileResponse("static/index.html")


@app.post("/analyze/")
async def analyze_outfit(
    shirt: UploadFile = File(..., description="Shirt image"),
    pant: UploadFile = File(..., description="Pant image"),
):
    # Validate content types
    allowed_types = {"image/jpeg", "image/png", "image/webp", "image/heic", "image/heif"}

    for upload, label in [(shirt, "shirt"), (pant, "pant")]:
        if upload.content_type and not any(
            t in upload.content_type for t in ["image/", "application/octet-stream"]
        ):
            raise HTTPException(
                status_code=400,
                detail=f"{label.capitalize()} must be an image file."
            )

    try:
        shirt_bytes = await shirt.read()
        pant_bytes = await pant.read()
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to read images: {str(e)}")

    if len(shirt_bytes) == 0 or len(pant_bytes) == 0:
        raise HTTPException(status_code=400, detail="One or both images are empty.")

    try:
        shirt_rgb = extract_dominant_color(shirt_bytes)
        pant_rgb = extract_dominant_color(pant_bytes)
    except Exception as e:
        raise HTTPException(status_code=422, detail=f"Color extraction failed: {str(e)}")

    shirt_color = rgb_to_color_name(*shirt_rgb)
    pant_color = rgb_to_color_name(*pant_rgb)
    shirt_hex = get_color_hex(*shirt_rgb)
    pant_hex = get_color_hex(*pant_rgb)

    result = get_outfit_verdict(shirt_color, pant_color)

    return JSONResponse(content={
        "shirt_color": shirt_color,
        "shirt_hex": shirt_hex,
        "pant_color": pant_color,
        "pant_hex": pant_hex,
        "verdict": result["verdict"],
        "score": result["score"],
        "message": result["message"],
    })


@app.get("/health")
async def health():
    return {"status": "ok"}


if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=False)
