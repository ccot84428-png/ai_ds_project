"""
Version Manager Module - Version Detection और Management
Installed versions को detect करता है और upgrade suggestions देता है
"""

import subprocess
import re
from typing import Optional, Dict, List, Tuple
from dataclasses import dataclass
from packaging import version
import platform

@dataclass
class InstalledVersion:
    """Installed version information"""
    tool_name: str
    installed_version: str
    latest_version: Optional[str]
    is_outdated: bool
    upgrade_available: bool
    installation_path: Optional[str]

class VersionManager:
    """Tool versions को manage करने के लिए class"""
    
    VERSION_COMMANDS = {
        'python': (['python', '--version'], r'Python (\d+\.\d+\.\d+)'),
        'node': (['node', '--version'], r'v(\d+\.\d+\.\d+)'),
        'npm': (['npm', '--version'], r'(\d+\.\d+\.\d+)'),
        'git': (['git', '--version'], r'git version (\d+\.\d+\.\d+)'),
        'docker': (['docker', '--version'], r'Docker version ([\d.]+)'),
        'java': (['java', '-version'], r'version "(\d+[\.\d]*)'),
        'go': (['go', 'version'], r'go(\d+\.\d+[\.\d]*)'),
        'rust': (['rustc', '--version'], r'rustc (\d+\.\d+\.\d+)'),
    }
    
    INSTALL_PATHS = {
        'python': {
            'windows': r'C:\Python*\python.exe',
            'linux': '/usr/bin/python*',
            'macos': '/usr/local/bin/python*'
        },
        'node': {
            'windows': r'C:\Program Files\nodejs\node.exe',
            'linux': '/usr/bin/node',
            'macos': '/usr/local/bin/node'
        },
        # Add more paths as needed
    }
    
    @staticmethod
    def get_installed_version(tool_name: str) -> Optional[str]:
        """
        Get installed version of a tool
        
        Args:
            tool_name: Tool name (python, node, git, etc.)
        
        Returns:
            Version string या None
        """
        if tool_name.lower() not in VersionManager.VERSION_COMMANDS:
            return None
        
        try:
            cmd, pattern = VersionManager.VERSION_COMMANDS[tool_name.lower()]
            output = subprocess.check_output(
                cmd,
                stderr=subprocess.STDOUT,
                universal_newlines=True,
                timeout=5
            )
            
            match = re.search(pattern, output, re.IGNORECASE)
            if match:
                return match.group(1)
            
            return None
        
        except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired):
            return None
    
    @staticmethod
    def get_installation_path(tool_name: str) -> Optional[str]:
        """
        Get installation path of a tool
        
        Args:
            tool_name: Tool name
        
        Returns:
            Installation path या None
        """
        try:
            if platform.system() == 'Windows':
                cmd = ['where', tool_name]
            else:
                cmd = ['which', tool_name]
            
            output = subprocess.check_output(
                cmd,
                universal_newlines=True,
                timeout=5
            ).strip()
            
            return output
        
        except (subprocess.CalledProcessError, FileNotFoundError):
            return None
    
    @staticmethod
    def is_version_outdated(installed: str, latest: str) -> bool:
        """
        Check if installed version is outdated
        
        Args:
            installed: Installed version string
            latest: Latest version string
        
        Returns:
            True if outdated
        """
        try:
            return version.parse(installed) < version.parse(latest)
        except Exception:
            return False
    
    @staticmethod
    def compare_versions(version1: str, version2: str) -> int:
        """
        Compare two versions
        
        Args:
            version1: First version
            version2: Second version
        
        Returns:
            -1 if version1 < version2
             0 if version1 == version2
             1 if version1 > version2
        """
        try:
            v1 = version.parse(version1)
            v2 = version.parse(version2)
            
            if v1 < v2:
                return -1
            elif v1 > v2:
                return 1
            else:
                return 0
        except Exception:
            return 0
    
    @classmethod
    def get_installed_version_info(
        cls,
        tool_name: str,
        latest_version: Optional[str] = None
    ) -> Optional[InstalledVersion]:
        """
        Get complete installed version info
        
        Args:
            tool_name: Tool name
            latest_version: Latest version (optional)
        
        Returns:
            InstalledVersion object या None
        """
        installed = cls.get_installed_version(tool_name)
        
        if not installed:
            return None
        
        is_outdated = False
        upgrade_available = False
        
        if latest_version:
            is_outdated = cls.is_version_outdated(installed, latest_version)
            upgrade_available = is_outdated
        
        return InstalledVersion(
            tool_name=tool_name,
            installed_version=installed,
            latest_version=latest_version,
            is_outdated=is_outdated,
            upgrade_available=upgrade_available,
            installation_path=cls.get_installation_path(tool_name)
        )
    
    @classmethod
    def check_all_tools(
        cls,
        tools: List[str],
        latest_versions: Optional[Dict[str, str]] = None
    ) -> Dict[str, Optional[InstalledVersion]]:
        """
        Check all tools at once
        
        Args:
            tools: List of tool names to check
            latest_versions: Dictionary of latest versions
        
        Returns:
            Dictionary of {tool_name: InstalledVersion}
        """
        if latest_versions is None:
            latest_versions = {}
        
        results = {}
        for tool in tools:
            latest = latest_versions.get(tool)
            results[tool] = cls.get_installed_version_info(tool, latest)
        
        return results
    
    @staticmethod
    def get_major_minor_version(version_string: str) -> Tuple[int, int]:
        """
        Extract major and minor version
        
        Args:
            version_string: Version string (e.g., "3.11.0")
        
        Returns:
            Tuple of (major, minor)
        """
        try:
            v = version.parse(version_string)
            return (v.major, v.minor)
        except Exception:
            return (0, 0)
    
    @staticmethod
    def version_supports_feature(
        installed_version: str,
        min_required_version: str
    ) -> bool:
        """
        Check if installed version supports required features
        
        Args:
            installed_version: Installed version
            min_required_version: Minimum required version
        
        Returns:
            True if version is sufficient
        """
        try:
            return version.parse(installed_version) >= version.parse(min_required_version)
        except Exception:
            return False


# Debug function
if __name__ == "__main__":
    manager = VersionManager()
    
    # Check common tools
    tools_to_check = ['python', 'node', 'git', 'docker']
    latest_versions = {
        'python': '3.12.0',
        'node': '20.10.0',
        'git': '2.42.0',
        'docker': '24.0.0'
    }
    
    print("=== Checking Installed Tools ===\n")
    results = manager.check_all_tools(tools_to_check, latest_versions)
    
    for tool_name, info in results.items():
        if info:
            print(f"Tool: {tool_name}")
            print(f"  Installed: {info.installed_version}")
            print(f"  Latest: {info.latest_version}")
            print(f"  Outdated: {info.is_outdated}")
            print(f"  Path: {info.installation_path}")
        else:
            print(f"Tool: {tool_name} - NOT INSTALLED")
        print()
