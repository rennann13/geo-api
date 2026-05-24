from fastapi import FastAPI
from app.routes.address_route import router as address_router

app = FastAPI(
    title="GEO API",
    description="Api de geolocalização encadeada",
    version="1.0.0"
)

app.include_router(address_router)

@app.get("/")
def heath_chek():
    return {'status': 'online'}