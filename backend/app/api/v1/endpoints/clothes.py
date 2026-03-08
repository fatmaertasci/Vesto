from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
from app.services.ai_service import AIService
from app.db.session import get_db
from app.models.all_models import Cloth

router = APIRouter()

@router.post("/upload")
async def upload_cloth(
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db)
):
    """
    Kıyafet resmi yükler ve AI pipeline'ından geçirir.
    Dönen veriyie göre veritabanına kayıt işlemi (önizleme sonrası) yapılır.
    """
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")
    
    # 1. Save File Locally
    import uuid
    import shutil
    import os
    
    file_ext = file.filename.split(".")[-1]
    filename = f"{uuid.uuid4()}.{file_ext}"
    upload_dir = "static/uploads"
    file_path = os.path.join(upload_dir, filename)
    
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    except Exception as e:
         raise HTTPException(status_code=500, detail=f"File upload failed: {str(e)}")
            
    # Read file content for AI
    with open(file_path, "rb") as f:
        file_content = f.read()
    
    # AI Pipeline (Asenkron)
    try:
        results = await AIService.process_image_pipeline(file_content)
    except Exception as e:
        print(f"AI Error: {e}")
        # Fallback if AI fails
        results = {
            "classification": {"category": "Top", "sub_category": "Unknown", "confidence": 0.0},
            "color": "#000000"
        }

    # 3. Save to DB
    # TODO: Get actual user from token
    # For now, get the demo user
    from sqlalchemy.future import select
    from app.models.all_models import User
    
    result = await db.execute(select(User).where(User.email == "demo@vesto.app"))
    user = result.scalars().first()
    
    if not user:
         # Create demo user if not exists (should be handled by seed, but callback)
         user = User(email="demo@vesto.app", full_name="Fatma", hashed_password="hashed_secret")
         db.add(user)
         await db.commit()
         await db.refresh(user)
    
    cloth = Cloth(
        user_id=user.id,
        category=results["classification"]["category"],
        sub_category=results["classification"]["sub_category"],
        color_hex=results["color"],
        image_url=f"/static/uploads/{filename}",
        style_vibe="Casual", # Default or AI detected
        material="Unknown"
    )
    
    db.add(cloth)
    await db.commit()
    await db.refresh(cloth)
    
    return {
        "id": cloth.id,
        "filename": filename,
        "image_url": cloth.image_url,
        "classification": results["classification"],
        "dominant_color": results["color"],
        "message": "Item added successfully"
    }

@router.get("/", response_model=List[dict])
async def read_clothes(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    from sqlalchemy.future import select
    result = await db.execute(select(Cloth).offset(skip).limit(limit))
    clothes = result.scalars().all()
    
    return [
        {
            "id": c.id,
            "category": c.category,
            "sub_category": c.sub_category,
            "color": c.color_hex,
            "image_url": c.image_url,
            "style": c.style_vibe
        }
        for c in clothes
    ]
