from fastapi import APIRouter
from app.api.v1.endpoints import clothes, users, outfits

api_router = APIRouter()
api_router.include_router(clothes.router, prefix="/clothes", tags=["clothes"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(outfits.router, prefix="/outfits", tags=["outfits"])

from app.services.weather_service import WeatherService

@api_router.get("/weather")
async def get_weather():
    return WeatherService.get_current_weather()
