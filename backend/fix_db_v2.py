import asyncio
from sqlalchemy.future import select
from app.db.session import SessionLocal
from app.models.all_models import Cloth

async def fix_categories():
    async with SessionLocal() as db:
        result = await db.execute(select(Cloth))
        clothes = result.scalars().all()
        
        for item in clothes:
            if item.category not in ["Top", "Bottom", "Shoes", "Outerwear"]:
                print(f"Fixing item {item.id}: {item.category} -> Top")
                item.category = "Top"
                item.sub_category = "Tshirt" # Default
        
        await db.commit()
        print("Categories fixed.")

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(fix_categories())
