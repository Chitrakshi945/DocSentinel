from fastapi import FastAPI
from app.config import PROJECT_NAME, VERSION
from api.routes import router 

app = FastAPI(
    title=PROJECT_NAME,
    version=VERSION,
)

app.include_router(router)
