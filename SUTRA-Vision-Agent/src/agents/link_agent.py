"""
Link Agent - Download Link Management और Download Orchestration
Downloads को intelligently manage करता है
"""

from typing import List, Dict, Optional, Callable
from src.core.os_detector import OSDetector
from src.core.link_validator import LinkValidator
from src.utils.downloader import Downloader, DownloadProgress
from src.database import get_database
from src.utils.logger import get_logger

class LinkAgent:
    """Download links को manage करने के लिए intelligent agent"""
    
    def __init__(self):
        self.os_detector = OSDetector()
        self.link_validator = LinkValidator()
        self.downloader = Downloader()
        self.database = get_database()
        self.logger = get_logger()
    
    def find_download_link(
        self,
        tool_name: str,
        version: Optional[str] = None,
        prefer_mirror: bool = True
    ) -> Optional[str]:
        """
        Find best download link for a tool
        
        Args:
            tool_name: Tool name
            version: Version (latest if None)
            prefer_mirror: Prefer mirror if available
        
        Returns:
            Best download URL
        """
        self.logger.section(f"Finding Download Link for {tool_name}")
        
        # Get version
        if not version:
            version = self.database.get_latest_version(tool_name)
            self.logger.info(f"Using latest version: {version}")
        
        # Get OS and architecture
        os_arch = self.os_detector.get_download_key()
        self.logger.info(f"Detected OS: {os_arch}")
        
        # Get link from database
        link_data = self.database.get_download_link(tool_name, version, os_arch)
        
        if not link_data:
            self.logger.error(f"No download link found for {tool_name} {version} on {os_arch}")
            return None
        
        # Get official and mirror links
        official = link_data.get('official')
        mirrors = [v for k, v in link_data.items() if k.startswith('mirror')]
        
        # Prefer mirror if requested
        if prefer_mirror and mirrors:
            working_mirror = self.link_validator.find_working_mirror(mirrors)
            if working_mirror:
                self.logger.info(f"✓ Using mirror: {working_mirror}")
                return working_mirror
        
        # Fallback to official
        if official:
            status = self.link_validator.check_link(official)
            if status.is_alive:
                self.logger.info(f"✓ Using official link")
                return official
        
        # Try all mirrors
        if mirrors:
            working_mirror = self.link_validator.find_working_mirror(mirrors)
            if working_mirror:
                self.logger.info(f"✓ Using available mirror: {working_mirror}")
                return working_mirror
        
        self.logger.error("No working download link found")
        return None
    
    def get_download_info(
        self,
        tool_name: str,
        version: Optional[str] = None
    ) -> Optional[Dict]:
        """
        Get complete download information
        
        Args:
            tool_name: Tool name
            version: Version (latest if None)
        
        Returns:
            Download information dictionary
        """
        if not version:
            version = self.database.get_latest_version(tool_name)
        
        os_arch = self.os_detector.get_download_key()
        link_data = self.database.get_download_link(tool_name, version, os_arch)
        
        if not link_data:
            return None
        
        return {
            'tool_name': tool_name,
            'version': version,
            'os_architecture': os_arch,
            'download_url': self.find_download_link(tool_name, version),
            'file_size': link_data.get('size'),
            'checksum': link_data.get('checksum'),
            'installer_type': link_data.get('installer_type'),
            'notes': link_data.get('notes'),
            'recommended_version': self.database.get_recommended_version(tool_name)
        }
    
    def smart_download(
        self,
        tool_name: str,
        version: Optional[str] = None,
        filename: Optional[str] = None,
        progress_callback: Optional[Callable] = None
    ) -> bool:
        """
        Intelligently download a tool
        
        Args:
            tool_name: Tool name
            version: Version
            filename: Output filename
            progress_callback: Progress callback
        
        Returns:
            True if successful
        """
        self.logger.section(f"Starting Smart Download: {tool_name}")
        
        # Get download info
        info = self.get_download_info(tool_name, version)
        if not info:
            self.logger.error(f"Could not find download info for {tool_name}")
            return False
        
        self.logger.info(f"Tool: {tool_name}")
        self.logger.info(f"Version: {info['version']}")
        self.logger.info(f"Size: {info['file_size']}")
        self.logger.info(f"URL: {info['download_url']}")
        
        # Download
        download_url = info['download_url']
        if not download_url:
            self.logger.error("No working download URL found")
            return False
        
        success = self.downloader.download(
            download_url,
            filename=filename,
            progress_callback=progress_callback,
            verify_checksum=info.get('checksum')
        )
        
        if success:
            self.logger.info(f"✓ {tool_name} downloaded successfully")
        else:
            self.logger.error(f"✗ Failed to download {tool_name}")
        
        return success
    
    def batch_download(
        self,
        tools: List[Dict],
        progress_callback: Optional[Callable] = None
    ) -> Dict[str, bool]:
        """
        Download multiple tools
        
        Args:
            tools: List of {'tool_name', 'version', 'filename'}
            progress_callback: Progress callback
        
        Returns:
            Dictionary of {tool: success}
        """
        self.logger.section("Batch Download Started")
        
        results = {}
        for i, tool_config in enumerate(tools, 1):
            self.logger.info(f"\n[{i}/{len(tools)}] Downloading {tool_config['tool_name']}...")
            success = self.smart_download(
                tool_config['tool_name'],
                tool_config.get('version'),
                tool_config.get('filename'),
                progress_callback
            )
            results[tool_config['tool_name']] = success
        
        self.logger.section("Batch Download Complete")
        return results


if __name__ == "__main__":
    agent = LinkAgent()
    
    # Find Python download link
    link = agent.find_download_link('python', prefer_mirror=True)
    print(f"Python download URL: {link}")
    
    # Get complete info
    info = agent.get_download_info('python')
    print(f"\nDownload Info:\n{info}")
