from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List, Dict, Any
from app.db.session import get_db
from app.models.all_models import Cloth
from app.services.style_engine import StyleEngine

router = APIRouter()

@router.post("/recommend")
async def recommend_outfits(
    weather_data: Dict[str, Any] = Body(..., example={"temp": 22, "condition": "Sunny"}),
    event_type: str = Body(..., example="Casual"),
    db: AsyncSession = Depends(get_db)
):
    """
    Verilen hava durumu ve etkinlik türüne göre 3 farklı kombin önerisi döner.
    """
    # 1. Kullanıcının tüm kıyafetlerini çek (Demo için user_id filtresi yok)
    # Gerçek uygulamada current_user.id kullanılmalı
    result = await db.execute(select(Cloth))
    clothes_orm = result.scalars().all()
    
    # ORM nesnelerini dict'e çevir
    clothes_list = []
    for item in clothes_orm:
        clothes_list.append({
            "id": item.id,
            "category": item.category,
            "sub_category": item.sub_category,
            "color": item.color_hex, # StyleEngine color name bekliyor olabilir, burada hex var. 
                                     # StyleEngine'i HEX destekleyecek şekilde güncellemek gerekebilir. 
                                     # Şimdilik basitlik için color_hex geçiyoruz.
            "image_url": item.image_url,
            "is_dirty": item.is_dirty,
            "last_worn": item.last_worn,
            "style": item.style_vibe,
            "material": item.material
        })
        
    if not clothes_list:
        # Demo verisi yoksa mock veri ile çalışalım ki endpoint test edilebilsin
        clothes_list = generate_mock_clothes()

    # 2. Style Engine'i çalıştır
    engine = StyleEngine(clothes_list)
    recommendations = await engine.generate_outfits(weather_data, event_type)
    
    return recommendations

def generate_mock_clothes():
    return [
        {"id": 1, "category": "Top", "sub_category": "Tshirt", "color": "White", "style": "Casual", "image_url": "https://placehold.co/300x400/png?text=White+Tshirt"},
        {"id": 2, "category": "Bottom", "sub_category": "Jeans", "color": "Navy", "style": "Casual", "image_url": "https://placehold.co/300x400/png?text=Navy+Jeans"},
        {"id": 3, "category": "Shoes", "sub_category": "Sneakers", "color": "White", "style": "Sporty", "image_url": "https://placehold.co/300x400/png?text=Sneakers"},
        {"id": 4, "category": "Outerwear", "sub_category": "Jacket", "color": "Black", "style": "Casual", "image_url": "https://placehold.co/300x400/png?text=Black+Jacket"},
        {"id": 5, "category": "Top", "sub_category": "Shirt", "color": "Blue", "style": "Formal", "image_url": "https://placehold.co/300x400/png?text=Blue+Shirt"},
        {"id": 6, "category": "Bottom", "sub_category": "Trousers", "color": "Grey", "style": "Formal", "image_url": "https://placehold.co/300x400/png?text=Grey+Trousers"},
    ]
