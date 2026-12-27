import uuid

from fastapi import APIRouter, UploadFile, File, HTTPException, Depends,Query
from sqlmodel import Session

try:
    from ..database import get_session
    from ..model import ImageAnalysis
    from ..services.image_processing import resize_image, save_resized_image, validate_image
    from ..services.ai_vision import OllamaResponseError, analyse_image
except ImportError:
    from database import get_session
    from model import ImageAnalysis
    from services.image_processing import resize_image, save_resized_image, validate_image
    from services.ai_vision import OllamaResponseError, analyse_image


router = APIRouter(
    prefix="/analyze_image",
    tags=["Analyze Image"],
)


async def analyze_Single_image(file: UploadFile, session: Session):
    """Validate, resize, save, analyze, and persist one uploaded crop image."""
    content =await file.read()
    
    validation_result = validate_image(content, file.content_type)
    if not validation_result["is_valid"]:
        raise HTTPException(status_code=400, detail=validation_result["message"])
    processed_image = resize_image(content)

    ext = file.filename.split(".")[-1]  if "." in file.filename else "jpg"
    unique_filename = f"{uuid.uuid4()}.{ext}"

    image_path = save_resized_image(processed_image, "uploads", unique_filename)
    try:
        result = await analyse_image(image_path, file.content_type)
    except OllamaResponseError as e:
        raise HTTPException(
            status_code=502,
            detail=f"Image analysis service failed: {e}",
        ) from e
    session.add(
        ImageAnalysis(image_path=image_path, analysis_result=result)
    )
    session.commit()
    print(f"Analysis result {file.filename}: {result}")
    return result

# multiimage processing
@router.post("/analyse/image/multi")
async def analyze_multiple_images(
    files: list[UploadFile] = File(...),
    session: Session = Depends(get_session),
):
    """Analyze each uploaded image and return its filename and detection result."""
    results = []
    for file in files:
        if not file.content_type or not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail=f"Invalid file type for {file.filename}. Please upload an image.")
        result = await analyze_Single_image(file, session)
        results.append({
            "filename": file.filename,
            "content_type": file.content_type,
            "result": result
        })

    return {
        "message": "Images analyzed successfully",
        "results": results
    }

@router.post("/analyze_image")        
async def analyze_image(
    file: UploadFile = File(...),
    session: Session = Depends(get_session),
):
    """Check the uploaded file type, analyze the image, and return its result."""
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Invalid file type. Please upload an image.")
    result = await analyze_Single_image(file, session)


    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "message": "Image analyzed successfully",
        "result": result
    }




@router.get("/analyze_image")
async def get_analyze_image(
    session: Session = Depends(get_session),
):
    """Return all image-analysis records stored in the database."""
    analyses = session.query(ImageAnalysis).all()
    return analyses

# get analysis by id
@router.get("/analyze_image/{analyze_id}")
async def get_analyze_image_by_id(
    analyze_id: int,
    session: Session = Depends(get_session),
):
    """Return the requested analysis record or raise HTTP 404 if it is missing."""
    analysis = session.query(ImageAnalysis).filter(ImageAnalysis.id == analyze_id).first()
    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found")
    return analysis