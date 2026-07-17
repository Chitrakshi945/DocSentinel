from fastapi import FastAPI
from app.config import PROJECT_NAME, VERSION

app = FastAPI(
    title=PROJECT_NAME,
    version=VERSION,
)

