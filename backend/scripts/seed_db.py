import asyncio
import random
from app.db.session import SessionLocal, engine, Base
from app.models.all_models import Cloth, User
from sqlalchemy.future import select

# Sample Data
SAMPLE_CLOTHES = [
    # Tops
    {"category": "Top", "sub_category": "T-Shirt", "color_hex": "#FFFFFF", "style_vibe": "Casual", "material": "Cotton"},
    {"category": "Top", "sub_category": "Blouse", "color_hex": "#000080", "style_vibe": "Smart Casual", "material": "Silk"},
    {"category": "Top", "sub_category": "Sweater", "color_hex": "#F5F5DC", "style_vibe": "Cozy", "material": "Wool"},
    {"category": "Top", "sub_category": "Hoodie", "color_hex": "#000000", "style_vibe": "Streetwear", "material": "Cotton"},
    
    # Bottoms
    {"category": "Bottom", "sub_category": "Jeans", "color_hex": "#0000FF", "style_vibe": "Casual", "material": "Denim"},
    {"category": "Bottom", "sub_category": "Skirt", "color_hex": "#FFC0CB", "style_vibe": "Chic", "material": "Polyester"},
    {"category": "Bottom", "sub_category": "Trousers", "color_hex": "#808080", "style_vibe": "Formal", "material": "Cotton"},
    
    # Shoes
    {"category": "Shoes", "sub_category": "Sneakers", "color_hex": "#FFFFFF", "style_vibe": "Sporty", "material": "Leather"},
    {"category": "Shoes", "sub_category": "Boots", "color_hex": "#8B4513", "style_vibe": "Outdoor", "material": "Leather"},
    
    # Outerwear
    {"category": "Outerwear", "sub_category": "Jacket", "color_hex": "#000000", "style_vibe": "Classic", "material": "Leather"},
    {"category": "Outerwear", "sub_category": "Coat", "color_hex": "#D2B48C", "style_vibe": "Elegant", "material": "Wool"},
]

async def seed_data():
    print("Creating tables...")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        
    async with SessionLocal() as session:
        # Check if user exists
        result = await session.execute(select(User).where(User.email == "demo@vesto.app"))
        user = result.scalars().first()
        
        if not user:
            print("Creating demo user...")
            user = User(email="demo@vesto.app", full_name="Fatma", hashed_password="hashed_secret")
            session.add(user)
            await session.commit()
            await session.refresh(user)
        else:
            print("Demo user already exists.")
            
        # Check if clothes exist
        result = await session.execute(select(Cloth).where(Cloth.user_id == user.id))
        existing_clothes = result.scalars().all()
        
        if not existing_clothes:
            print(f"Adding {len(SAMPLE_CLOTHES)} sample clothes...")
            for item in SAMPLE_CLOTHES:
                cloth = Cloth(
                    user_id=user.id,
                    category=item["category"],
                    sub_category=item["sub_category"],
                    color_hex=item["color_hex"],
                    style_vibe=item["style_vibe"],
                    material=item["material"],
                    # Placeholder images (using generated colored rectangles for now if needed, 
                    # but app might just show icons if image is null/empty, let's provide a placeholder URL)
                    image_url=f"https://placehold.co/400x600/{item['color_hex'].replace('#', '')}/FFFFFF/png?text={item['sub_category']}" 
                )
                session.add(cloth)
            await session.commit()
            print("Clothes added successfully!")
        else:
            print("Clothes already exist.")

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(seed_data())
