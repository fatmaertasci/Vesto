from fastapi import APIRouter, HTTPException

router = APIRouter()

@router.get("/")
def read_users():
    return [{"username": "vesto_user", "email": "user@vesto.ai"}]

@router.get("/me")
def read_user_me():
    return {"username": "vesto_user", "email": "user@vesto.ai"}
