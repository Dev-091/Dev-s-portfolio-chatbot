
from fastapi import FastAPI

from app.routes.profile import router as profile_router
from app.routes.chat import router as chat_router
from app.routes.jd import router as jd_router

app = FastAPI(
    title="Dev's Portfolio Chatbot API",
    description="AI-powered conversational portfolio of Dev Sharma",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Dev's Portfolio Chatbot API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Dev's Portfolio Chatbot"
    }


# Register profile routes
app.include_router(profile_router)

# Register chat routes
app.include_router(chat_router)

# Register JD routes
app.include_router(jd_router)