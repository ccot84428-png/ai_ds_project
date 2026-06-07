"""
Setup Agent - Automated Setup और Installation Orchestration
Complete setup को automate करता है
"""

from typing import List, Dict, Optional, Callable
from src.core.os_detector import OSDetector, OperatingSystem
from src.core.version_manager import VersionManager
from src.utils.installer import Installer
from src.utils.logger import get_logger
from src.agents.link_agent import LinkAgent
import json
from pathlib import Path

class SetupAgent:
    """Complete setup को manage करने के लिए intelligent agent"""
    
    def __init__(self):
        self.os_detector = OSDetector()
        self.version_manager = VersionManager()
        self.installer = Installer()
        self.link_agent = LinkAgent()
        self.logger = get_logger()
    
    def check_prerequisites(self, required_tools: List[str]) -> Dict[str, Optional[str]]:
        """
        Check if required tools are installed
        
        Args:
            required_tools: List of tool names
        
        Returns:
            Dictionary of {tool: version}
        """
        self.logger.section("Checking Prerequisites")
        
        installed = {}
        for tool in required_tools:
            version = self.version_manager.get_installed_version(tool)
            status = "✓" if version else "✗"
            self.logger.info(f"{status} {tool}: {version or 'Not installed'}")
            installed[tool] = version
        
        return installed
    
    def get_missing_tools(
        self,
        required_tools: List[str],
        versions: Optional[Dict[str, str]] = None
    ) -> Dict[str, str]:
        """
        Get list of missing or outdated tools
        
        Args:
            required_tools: List of required tool names
            versions: Required versions dictionary
        
        Returns:
            Dictionary of {tool: required_version}
        """
        self.logger.section("Identifying Missing Tools")
        
        missing = {}
        
        for tool in required_tools:
            installed = self.version_manager.get_installed_version(tool)
            
            if not installed:
                required = versions.get(tool, 'latest') if versions else 'latest'
                missing[tool] = required
                self.logger.warning(f"Missing: {tool} (required: {required})")
            else:
                required = versions.get(tool) if versions else None
                if required:
                    if self.version_manager.is_version_outdated(installed, required):
                        missing[tool] = required
                        self.logger.warning(f"Outdated: {tool} ({installed} < {required})")
                    else:
                        self.logger.info(f"✓ {tool} {installed} is up to date")
                else:
                    self.logger.info(f"✓ {tool} {installed} is installed")
        
        return missing
    
    def setup_single_tool(
        self,
        tool_name: str,
        version: Optional[str] = None,
        install_path: Optional[str] = None,
        progress_callback: Optional[Callable] = None
    ) -> bool:
        """
        Setup a single tool (download and install)
        
        Args:
            tool_name: Tool name
            version: Version to install
            install_path: Custom installation path
            progress_callback: Progress callback
        
        Returns:
            True if successful
        """
        self.logger.section(f"Setting Up {tool_name}")
        
        # Download
        self.logger.info(f"Step 1: Downloading {tool_name}...")
        filename = f"{tool_name}_installer"
        
        success = self.link_agent.smart_download(
            tool_name,
            version=version,
            filename=filename,
            progress_callback=progress_callback
        )
        
        if not success:
            self.logger.error(f"Failed to download {tool_name}")
            return False
        
        # Install
        self.logger.info(f"\nStep 2: Installing {tool_name}...")
        installer_path = f"downloads/{filename}"
        
        if install_path:
            success = self.installer.install_with_custom_path(
                installer_path,
                install_path
            )
        else:
            success = self.installer.run_installer(installer_path)
        
        if not success:
            self.logger.error(f"Failed to install {tool_name}")
            return False
        
        # Verify
        self.logger.info(f"\nStep 3: Verifying installation...")
        if self.installer.verify_installation(tool_name):
            self.logger.info(f"✓ {tool_name} installed successfully")
            
            # Get installed version
            installed = self.version_manager.get_installed_version(tool_name)
            if installed:
                self.logger.info(f"  Version: {installed}")
            
            return True
        else:
            self.logger.error(f"Installation verification failed")
            return False
    
    def setup_environment(
        self,
        environment_name: str = "SUTRA",
        tools: Optional[List[Dict]] = None
    ) -> Dict[str, bool]:
        """
        Setup complete environment
        
        Args:
            environment_name: Environment name
            tools: List of tools to setup [{'name': 'python', 'version': '3.12.0'}]
        
        Returns:
            Dictionary of {tool: success}
        """
        self.logger.section(f"Setting Up {environment_name} Environment")
        
        # Default tools
        if not tools:
            tools = [
                {'name': 'python', 'version': '3.12.0'},
                {'name': 'node', 'version': '20.10.0'},
                {'name': 'git', 'version': '2.42.0'},
                {'name': 'docker', 'version': '24.0.0'}
            ]
        
        # System info
        system_info = self.os_detector.get_system_info()
        self.logger.info(f"OS: {system_info.os.value}")
        self.logger.info(f"Architecture: {system_info.architecture.value}")
        self.logger.info(f"Python: {system_info.python_version}")
        
        # Setup tools
        results = {}
        for i, tool_config in enumerate(tools, 1):
            self.logger.info(f"\n[{i}/{len(tools)}] Setting up {tool_config['name']}...")
            
            success = self.setup_single_tool(
                tool_config['name'],
                version=tool_config.get('version')
            )
            results[tool_config['name']] = success
        
        # Summary
        self.logger.section("Setup Summary")
        successful = sum(1 for v in results.values() if v)
        self.logger.info(f"Successfully installed: {successful}/{len(results)}")
        
        for tool, success in results.items():
            status = "✓" if success else "✗"
            self.logger.info(f"{status} {tool}")
        
        return results
    
    def generate_setup_report(self, results: Dict[str, bool]) -> str:
        """
        Generate setup report
        
        Args:
            results: Setup results dictionary
        
        Returns:
            Report string
        """
        report = "SUTRA Vision Agent - Setup Report\n"
        report += "=" * 50 + "\n\n"
        report += f"Date: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        
        # System info
        system_info = self.os_detector.get_system_info()
        report += "System Information:\n"
        report += f"  OS: {system_info.os.value} {system_info.os_version}\n"
        report += f"  Architecture: {system_info.architecture.value}\n"
        report += f"  RAM: {system_info.ram_gb:.1f} GB\n\n"
        
        # Results
        report += "Installation Results:\n"
        for tool, success in results.items():
            status = "SUCCESS" if success else "FAILED"
            version = self.version_manager.get_installed_version(tool)
            report += f"  {tool}: {status}"
            if version:
                report += f" (v{version})"
            report += "\n"
        
        return report


if __name__ == "__main__":
    agent = SetupAgent()
    
    # Check prerequisites
    tools = ['python', 'node', 'git']
    installed = agent.check_prerequisites(tools)
    
    # Get missing tools
    required_versions = {
        'python': '3.10.0',
        'node': '16.0.0'
    }
    missing = agent.get_missing_tools(tools, required_versions)
    print(f"\nMissing tools: {missing}")
