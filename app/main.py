from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from app.api.v1.router import router as v1_router

app = FastAPI(
    title="Справочник Организаций",
    description="Аутентификация через заголовок **X-API-Key**.",
    version="1.0.0",
)

app.include_router(v1_router, prefix="/api/v1")


@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")


@app.get("/health", tags=["Система"])
def health_check():
    return {"status": "ok"}
