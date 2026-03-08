import asyncio
from sqlalchemy.future import select
from app.db.session import SessionLocal
from app.models.all_models import Cloth
from app.core.config import settings
import os

async def check_clothes():
    print(f"Database URL: {settings.DATABASE_URL}")
    print(f"CWD: {os.getcwd()}")
    async with SessionLocal() as db:
        result = await db.execute(select(Cloth))
        clothes = result.scalars().all()
        
        print(f"Total Clothes: {len(clothes)}")
        for item in clothes:
            print(f"ID: {item.id}, Category: {item.category}, URL: {item.image_url}")

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(check_clothes())
