"""
API Routes - FastAPI endpoint definitions
API के सभी routes define करते हैं
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks, Query
from fastapi.responses import JSONResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional, Dict
import uuid
from src.api.handlers import APIHandlers, DownloadHandler
from src.utils.logger import get_logger

# Initialize FastAPI app
app = FastAPI(
    title="SUTRA Vision Agent API",
    description="Smart Download & Setup System for Development Tools",
    version="1.0.0"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize handlers
handlers = APIHandlers()
download_handler = DownloadHandler()
logger = get_logger()

# ==================== Health Check ====================
@app.get("/health")
@app.get("/api/health")
async def health_check():
    """API health check"""
    return handlers.health_check()


# ==================== Tools Endpoints ====================
@app.get("/api/tools")
async def list_tools():
    """List all available tools"""
    try:
        return handlers.list_tools()
    except Exception as e:
        logger.error(f"Error listing tools: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/tools/{tool_name}")
async def get_tool_details(tool_name: str):
    """Get details of a specific tool"""
    try:
        return handlers.get_tool_details(tool_name)
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting tool details: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/tools/{tool_name}/download")
async def get_download_link(
    tool_name: str,
    os: str = Query(...),
    arch: str = Query(...),
    version: Optional[str] = None
):
    """Get download link for a tool"""
    try:
        return handlers.get_download_link(tool_name, os, arch, version)
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting download link: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ==================== System Detection Endpoints ====================
@app.get("/api/system/detect")
async def detect_system():
    """Detect user's system information"""
    try:
        return handlers.detect_system()
    except Exception as e:
        logger.error(f"Error detecting system: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/system/analysis")
async def get_system_analysis():
    """Get complete system analysis"""
    try:
        return handlers.get_system_analysis()
    except Exception as e:
        logger.error(f"Error getting system analysis: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ==================== Download Endpoints ====================
@app.post("/api/download/start")
async def start_download(
    tool_name: str = Query(...),
    version: Optional[str] = None,
    background_tasks: BackgroundTasks = None
):
    """Start a download"""
    try:
        result = handlers.start_download(tool_name, version)
        
        # Start background download
        if background_tasks:
            download_id = result['download_id']
            # background_tasks.add_task(
            #     download_handler.download_with_progress,
            #     download_id,
            #     tool_name,
            #     handlers.link_agent.find_download_link(tool_name, version)
            # )
        
        return result
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error starting download: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/download/status/{download_id}")
async def get_download_status(download_id: str):
    """Get download status"""
    try:
        return handlers.get_download_status(download_id)
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting download status: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ==================== Installation Endpoints ====================
@app.get("/api/install/{tool_name}")
async def get_installation_guide(tool_name: str):
    """Get installation guide for a tool"""
    try:
        return handlers.get_installation_guide(tool_name)
    except Exception as e:
        logger.error(f"Error getting installation guide: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/install/{tool_name}/verify")
async def verify_installation(tool_name: str):
    """Verify if a tool is installed"""
    try:
        return handlers.verify_installation(tool_name)
    except Exception as e:
        logger.error(f"Error verifying installation: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ==================== Setup Endpoints ====================
@app.get("/api/setup/recommend")
async def recommend_setup(use_case: str = "general"):
    """Get recommended setup for use case"""
    try:
        return handlers.recommend_setup(use_case)
    except Exception as e:
        logger.error(f"Error recommending setup: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/setup/check-prerequisites")
async def check_prerequisites(tools: List[str]):
    """Check if prerequisites are installed"""
    try:
        return handlers.check_prerequisites(tools)
    except Exception as e:
        logger.error(f"Error checking prerequisites: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/setup/identify-missing")
async def identify_missing_tools(
    required_tools: List[str],
    versions: Optional[Dict[str, str]] = None
):
    """Identify missing or outdated tools"""
    try:
        return handlers.get_missing_tools(required_tools, versions)
    except Exception as e:
        logger.error(f"Error identifying missing tools: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ==================== Error Handlers ====================
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Custom HTTP exception handler"""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": True,
            "message": exc.detail,
            "status_code": exc.status_code
        }
    )


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """General exception handler"""
    logger.error(f"Unhandled exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={
            "error": True,
            "message": "Internal server error",
            "status_code": 500
        }
    )


# ==================== API Documentation ====================
@app.get("/api/docs")
async def api_docs():
    """API documentation"""
    return {
        "title": "SUTRA Vision Agent API",
        "version": "1.0.0",
        "description": "Smart Download & Setup System for Development Tools",
        "endpoints": {
            "tools": "/api/tools",
            "system": "/api/system/detect",
            "download": "/api/download/start",
            "install": "/api/install/{tool}",
            "setup": "/api/setup/recommend"
        },
        "documentation": "/docs"
    }


if __name__ == "__main__":
    import uvicorn
    
    logger.info("Starting SUTRA Vision Agent API Server...")
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )
