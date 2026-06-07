"""
SUTRA Vision Agent - FastAPI Main Application
Advanced AI-Powered Digital Mentor Python Service
"""

import os
import logging
from fastapi import FastAPI, File, UploadFile, WebSocket
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import routers
from routers import vision, trading, memory, guidance, health

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ============================================================
# LIFESPAN EVENTS
# ============================================================

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application startup and shutdown events"""
    logger.info("🚀 SUTRA Vision Agent Python Service Starting...")
    # Startup logic here
    yield
    logger.info("🛑 SUTRA Vision Agent Python Service Shutting Down...")
    # Shutdown logic here

# ============================================================
# FASTAPI APP INITIALIZATION
# ============================================================

app = FastAPI(
    title="SUTRA Vision Agent",
    description="Advanced AI-Powered Digital Mentor - Python Service",
    version="1.0.0",
    lifespan=lifespan
)

# ============================================================
# CORS MIDDLEWARE
# ============================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================
# ROUTE INCLUDES
# ============================================================

app.include_router(health.router, prefix="/health", tags=["Health"])
app.include_router(vision.router, prefix="/api/vision", tags=["Vision"])
app.include_router(trading.router, prefix="/api/trading", tags=["Trading"])
app.include_router(memory.router, prefix="/api/memory", tags=["Memory"])
app.include_router(guidance.router, prefix="/api/guidance", tags=["Guidance"])

# ============================================================
# ROOT ENDPOINT
# ============================================================

@app.get("/")
async def root():
    """Root endpoint with service information"""
    return {
        "service": "SUTRA Vision Agent - Python Service",
        "version": "1.0.0",
        "status": "active",
        "features": [
            "Computer Vision",
            "Trading Analysis",
            "Memory Management",
            "AI Guidance",
            "LLM Integration"
        ]
    }

# ============================================================
# ERROR HANDLERS
# ============================================================

@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """Global exception handler"""
    logger.error(f"Error: {exc}")
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "Internal Server Error",
            "detail": str(exc) if os.getenv("NODE_ENV") == "development" else None
        }
    )

if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=int(os.getenv("PYTHON_SERVICE_PORT", 5000)),
        log_level="info"
    )
