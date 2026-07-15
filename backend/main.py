from fastapi import FastAPI

app = FastAPI(
    title="DocSentinel API",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to DocSentinel 🚀"
    }