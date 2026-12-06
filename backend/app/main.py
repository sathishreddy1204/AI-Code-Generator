import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from app.generator import generate_code

app = FastAPI(
    title="AI Code Generator API",
    version="1.0.0",
    description="Generate starter code from a prompt and framework selection.",
)

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class GenerateRequest(BaseModel):
    prompt: str = Field(..., min_length=5, description="What code should be generated?")
    language: str = Field(default="python", description="Programming language")
    framework: str = Field(default="fastapi", description="Framework or stack")


@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "message": "AI Code Generator is running.",
        "environment": os.getenv("APP_ENV", "development"),
    }


@app.post("/api/generate")
def generate(request: GenerateRequest):
    result = generate_code(request.prompt, request.language, request.framework)
    return {
        "status": "success",
        **result,
    }


@app.get("/")
def root():
    return {"status": "success", "message": "Hello, World! 🚀"}
