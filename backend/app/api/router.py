from fastapi import APIRouter

from .routers import certificate, insights, missions, scanner, users

api_router = APIRouter(prefix="/api")
api_router.include_router(users.router)
api_router.include_router(scanner.router)
api_router.include_router(missions.router)
api_router.include_router(certificate.router)
api_router.include_router(insights.router)
