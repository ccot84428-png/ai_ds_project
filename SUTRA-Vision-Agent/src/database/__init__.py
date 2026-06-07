"""
__init__.py - Database Package Initialization
"""

import json
from pathlib import Path
from typing import Dict, Any

class DatabaseManager:
    """Database files को manage करने के लिए class"""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatabaseManager, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        
        self._initialized = True
        self.db_dir = Path(__file__).parent
        
        self.links_db = self._load_json('links_db.json')
        self.versions_db = self._load_json('versions_db.json')
        self.mirrors_db = self._load_json('mirrors_db.json')
    
    def _load_json(self, filename: str) -> Dict[str, Any]:
        """Load JSON database file"""
        try:
            file_path = self.db_dir / filename
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"Error loading {filename}: {e}")
            return {}
    
    def get_tool_links(self, tool_name: str) -> Dict[str, Any]:
        """Get all links for a tool"""
        return self.links_db.get(tool_name, {})
    
    def get_tool_versions(self, tool_name: str) -> list:
        """Get all versions of a tool"""
        tool_data = self.links_db.get(tool_name, {})
        return list(tool_data.get('versions', {}).keys())
    
    def get_latest_version(self, tool_name: str) -> str:
        """Get latest stable version of a tool"""
        tool_data = self.links_db.get(tool_name, {})
        return tool_data.get('latest_stable', '')
    
    def get_recommended_version(self, tool_name: str) -> str:
        """Get recommended version of a tool"""
        tool_data = self.links_db.get(tool_name, {})
        return tool_data.get('recommended', '')
    
    def get_download_link(self, tool_name: str, version: str, os_arch: str) -> Dict[str, Any]:
        """Get download link for specific tool, version and OS"""
        tool_data = self.links_db.get(tool_name, {})
        version_data = tool_data.get('versions', {}).get(version, {})
        return version_data.get(os_arch, {})
    
    def get_compatibility_info(self, tool_name: str, version: str) -> Dict[str, Any]:
        """Get version compatibility info"""
        compat_data = self.versions_db.get('version_compatibility', {})
        tool_compat = compat_data.get(tool_name, {})
        return tool_compat.get(version, {})
    
    def get_mirrors_for_region(self, region: str) -> list:
        """Get preferred mirrors for region"""
        regional = self.mirrors_db.get('regional_routing', {})
        region_data = regional.get(region, {})
        return region_data.get('preferred_mirrors', [])
    
    def get_mirror_url(self, tool_name: str, version: str) -> str:
        """Get mirror URL for a tool version"""
        # This would resolve to actual mirror based on user location
        pass


def get_database() -> DatabaseManager:
    """Get database manager instance"""
    return DatabaseManager()


__all__ = ['DatabaseManager', 'get_database']
