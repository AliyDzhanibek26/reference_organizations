from fastapi import APIRouter

from app.api.v1 import buildings, organizations

router = APIRouter()
router.include_router(organizations.router)
router.include_router(buildings.router)
