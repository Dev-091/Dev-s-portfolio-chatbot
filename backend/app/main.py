
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.profile import router as profile_router
from app.routes.chat import router as chat_router
from app.routes.jd import router as jd_router

app = FastAPI(
    title="Dev's Portfolio Chatbot API",
    description="AI-powered conversational portfolio of Dev Sharma",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "https://dev-s-portfolio-chatbot.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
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


app.include_router(profile_router)
app.include_router(chat_router)
app.include_router(jd_router)
