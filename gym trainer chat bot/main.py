from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from enum import Enum
import google.generativeai as genai
from dotenv import load_dotenv
import os
import json
from datetime import datetime
import logging

# ----------------------------
# Logging Configuration
# ----------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ----------------------------
# Load Environment Variables
# ----------------------------
load_dotenv()

# ----------------------------
# Enums for Controlled Choices
# ----------------------------
class FitnessLevel(str, Enum):
    Beginner = "Beginner"
    Intermediate = "Intermediate"
    Advanced = "Advanced"

class FitnessGoal(str, Enum):
    WeightLoss = "Weight Loss"
    MuscleGain = "Muscle Gain"
    GeneralFitness = "General Fitness"

# ----------------------------
# Pydantic Models
# ----------------------------
class UserProfile(BaseModel):
    gender: str = Field(..., description="User's gender (Male/Female)")
    age: int = Field(..., description="User's age", ge=18, le=100)
    fitness_level: FitnessLevel
    goals: FitnessGoal

class ChatRequest(BaseModel):
    message: str = Field(..., description="User's message to the trainer")
    user_profile: UserProfile = Field(..., description="User's profile information")

# ----------------------------
# FastAPI App Initialization
# ----------------------------
app = FastAPI(
    title="Personal Gym Trainer API",
    description="API for personal gym trainer chatbot",
    version="1.0.0"
)

# ----------------------------
# Gemini API Configuration
# ----------------------------
try:
    genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
    model = genai.GenerativeModel("gemini-2.0-flash")
    logger.info("Successfully initialized Gemini API")
except Exception as e:
    logger.error(f"Failed to initialize Gemini API: {str(e)}")
    raise ValueError("Failed to initialize Gemini API. Please check your API key.")

# ----------------------------
# Global Exception Handler
# ----------------------------
@app.exception_handler(Exception)
async def exception_handler(request: Request, exc: Exception):
    logger.error(f"An error occurred: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={
            "error": str(exc),
            "timestamp": datetime.now().isoformat(),
            "success": False
        }
    )

# ----------------------------
# Fitness Context Generator
# ----------------------------
def get_fitness_context(user_profile: UserProfile) -> str:
    return f"""You are a personal gym trainer. The user is a {user_profile.gender}, {user_profile.age} years old,
with {user_profile.fitness_level.value} fitness level and wants to achieve {user_profile.goals.value}.
Provide personalized workout advice and motivation.

Format your response in markdown with clear sections:
1. Workout Recommendations
2. Nutrition Tips
3. Motivational Message

Keep responses concise and actionable.
"""

# ----------------------------
# Main Chat Endpoint
# ----------------------------
@app.post("/chat", response_model=Dict[str, Any])
async def chat_endpoint(request: ChatRequest):
    try:
        # Generate fitness-based context
        context = get_fitness_context(request.user_profile)

        # Generate response using Gemini
        response = model.generate_content(
            f"{context}\n\nUser: {request.message}\nTrainer:"
        )

        return {
            "response": response.text,
            "context": context,
            "timestamp": datetime.now().isoformat(),
            "success": True
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail={
                "error": str(e),
                "timestamp": datetime.now().isoformat(),
                "success": False
            }
        )

# ----------------------------
# Health Check Endpoint
# ----------------------------
@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

# ----------------------------
# Run the app (for development)
# ----------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
