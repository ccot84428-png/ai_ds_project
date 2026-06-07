"""
API Handlers - Business logic for API endpoints
API requests को handle करते हैं
"""

from typing import Dict, List, Optional, Callable
from fastapi import HTTPException
from src.agents.vision_agent import VisionAgent
from src.agents.link_agent import LinkAgent
from src.agents.setup_agent import SetupAgent
from src.core.os_detector import OSDetector
from src.utils.logger import get_logger

class APIHandlers:
    """API request handlers"""
    
    def __init__(self):
        self.vision_agent = VisionAgent()
        self.link_agent = LinkAgent()
        self.setup_agent = SetupAgent()
        self.os_detector = OSDetector()
        self.logger = get_logger()
        self.active_downloads = {}
    
    # Tools Endpoints
    def list_tools(self) -> Dict:
        """List all available tools"""
        from src.database import get_database
        db = get_database()
        
        tools = []
        for tool_name in db.links_db.keys():
            tool_data = db.links_db[tool_name]
            tools.append({
                'name': tool_name,
                'latest_version': tool_data.get('latest_stable'),
                'recommended': tool_data.get('recommended'),
                'description': tool_data.get('description', '')
            })
        
        return {'tools': tools, 'count': len(tools)}
    
    def get_tool_details(self, tool_name: str) -> Dict:
        """Get tool details"""
        from src.database import get_database
        db = get_database()
        
        tool_data = db.links_db.get(tool_name)
        if not tool_data:
            raise HTTPException(status_code=404, detail=f"Tool {tool_name} not found")
        
        versions = list(tool_data.get('versions', {}).keys())
        
        return {
            'name': tool_name,
            'latest_version': tool_data.get('latest_stable'),
            'recommended': tool_data.get('recommended'),
            'available_versions': versions,
            'notes': tool_data.get('installation_notes', ''),
            'system_requirements': tool_data.get('requirements', {})
        }
    
    def get_download_link(
        self,
        tool_name: str,
        os: str,
        arch: str,
        version: Optional[str] = None
    ) -> Dict:
        """Get download link for specific tool"""
        link = self.link_agent.find_download_link(tool_name, version)
        
        if not link:
            raise HTTPException(
                status_code=404,
                detail=f"Download link not found for {tool_name}"
            )
        
        info = self.link_agent.get_download_info(tool_name, version)
        
        return {
            'tool_name': tool_name,
            'version': info['version'],
            'download_url': link,
            'file_size': info['file_size'],
            'checksum': info['checksum'],
            'installer_type': info['installer_type']
        }
    
    # System Endpoints
    def detect_system(self) -> Dict:
        """Detect user's system"""
        system_info = self.os_detector.get_system_info()
        
        return {
            'os': system_info.os.value,
            'os_version': system_info.os_version,
            'architecture': system_info.architecture.value,
            'is_64bit': system_info.is_64bit,
            'is_wsl': system_info.is_wsl,
            'python_version': system_info.python_version,
            'processor': system_info.processor,
            'ram_gb': system_info.ram_gb,
            'download_key': self.os_detector.get_download_key()
        }
    
    def get_system_analysis(self) -> Dict:
        """Get complete system analysis"""
        return self.vision_agent.get_system_analysis()
    
    # Download Endpoints
    def start_download(
        self,
        tool_name: str,
        version: Optional[str] = None,
        download_id: Optional[str] = None
    ) -> Dict:
        """Start a download"""
        import uuid
        
        if not download_id:
            download_id = str(uuid.uuid4())
        
        # Get download info
        info = self.link_agent.get_download_info(tool_name, version)
        if not info:
            raise HTTPException(status_code=404, detail="Download info not found")
        
        # Store download info
        self.active_downloads[download_id] = {
            'tool_name': tool_name,
            'version': info['version'],
            'url': info['download_url'],
            'status': 'pending',
            'progress': 0
        }
        
        return {
            'download_id': download_id,
            'tool_name': tool_name,
            'version': info['version'],
            'status': 'pending'
        }
    
    def get_download_status(self, download_id: str) -> Dict:
        """Get download status"""
        if download_id not in self.active_downloads:
            raise HTTPException(status_code=404, detail="Download not found")
        
        download = self.active_downloads[download_id]
        return {
            'download_id': download_id,
            'tool_name': download['tool_name'],
            'status': download['status'],
            'progress': download['progress'],
            'version': download['version']
        }
    
    # Installation Endpoints
    def get_installation_guide(self, tool_name: str) -> Dict:
        """Get installation guide for a tool"""
        guide = self.setup_agent.installer.get_installation_guide(tool_name)
        return guide
    
    def verify_installation(self, tool_name: str) -> Dict:
        """Verify if tool is installed"""
        from src.core.version_manager import VersionManager
        
        vm = VersionManager()
        version = vm.get_installed_version(tool_name)
        path = vm.get_installation_path(tool_name)
        
        return {
            'tool_name': tool_name,
            'installed': version is not None,
            'version': version,
            'installation_path': path
        }
    
    # Setup Endpoints
    def recommend_setup(self, use_case: str = "general") -> Dict:
        """Get recommended setup"""
        recommendations = self.vision_agent.recommend_setup(use_case)
        
        return {
            'use_case': use_case,
            'recommended_tools': recommendations,
            'description': f"Recommended setup for {use_case}"
        }
    
    def check_prerequisites(self, required_tools: List[str]) -> Dict:
        """Check if prerequisites are met"""
        results = self.setup_agent.check_prerequisites(required_tools)
        
        missing = {}
        for tool, version in results.items():
            if not version:
                missing[tool] = "Not installed"
        
        return {
            'installed_tools': {k: v for k, v in results.items() if v},
            'missing_tools': missing,
            'all_present': len(missing) == 0
        }
    
    def get_missing_tools(
        self,
        required_tools: List[str],
        versions: Optional[Dict[str, str]] = None
    ) -> Dict:
        """Get list of missing tools"""
        missing = self.setup_agent.get_missing_tools(required_tools, versions)
        
        return {
            'required_tools': required_tools,
            'missing_tools': missing,
            'total_missing': len(missing)
        }
    
    # Health Check
    def health_check(self) -> Dict:
        """API health check"""
        return {
            'status': 'healthy',
            'service': 'SUTRA-Vision-Agent',
            'version': '1.0.0'
        }


class DownloadHandler:
    """Handle downloads with progress tracking"""
    
    def __init__(self):
        self.logger = get_logger()
        self.downloads = {}
    
    def download_with_progress(
        self,
        download_id: str,
        tool_name: str,
        url: str,
        progress_callback: Callable
    ) -> bool:
        """Download with progress tracking"""
        from src.utils.downloader import Downloader
        
        downloader = Downloader()
        
        return downloader.download(
            url,
            filename=f"{tool_name}_installer",
            progress_callback=progress_callback
        )


if __name__ == "__main__":
    handlers = APIHandlers()
    
    # Test
    tools = handlers.list_tools()
    print(f"Available tools: {len(tools['tools'])}")
    
    system = handlers.detect_system()
    print(f"System: {system['os']} {system['architecture']}")
