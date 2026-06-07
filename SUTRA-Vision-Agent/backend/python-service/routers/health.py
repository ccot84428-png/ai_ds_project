"""
Health check routes for Python service
"""

from fastapi import APIRouter
import time
import psutil
import os

router = APIRouter()

@router.get("/")
async def health():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": time.time(),
        "uptime": time.process_time(),
        "environment": os.getenv("NODE_ENV", "development")
    }

@router.get("/ready")
async def ready():
    """Readiness check endpoint"""
    try:
        # Add database and service checks
        return {
            "ready": True,
            "services": {
                "database": "connected",
                "llm": "available",
                "vision": "ready"
            }
        }
    except Exception as e:
        return {
            "ready": False,
            "error": str(e)
        }

@router.get("/metrics")
async def metrics():
    """System metrics endpoint"""
    cpu_percent = psutil.cpu_percent(interval=1)
    memory_info = psutil.virtual_memory()
    
    return {
        "cpu_usage": cpu_percent,
        "memory": {
            "total": memory_info.total,
            "used": memory_info.used,
            "percent": memory_info.percent
        }
    }
