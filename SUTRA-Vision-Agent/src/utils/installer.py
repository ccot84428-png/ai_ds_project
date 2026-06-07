"""
Installer Module - Automatic Installation Management
Tools को automatically install करता है
"""

import subprocess
import os
import sys
import platform
from pathlib import Path
from typing import Optional, List, Dict, Callable
import json

class Installer:
    """Installation management class"""
    
    def __init__(self):
        """Initialize Installer"""
        self.os_type = platform.system()
        self.is_windows = self.os_type == 'Windows'
        self.is_macos = self.os_type == 'Darwin'
        self.is_linux = self.os_type == 'Linux'
    
    def run_installer(
        self,
        installer_path: str,
        silent: bool = True,
        install_args: Optional[List[str]] = None,
        progress_callback: Optional[Callable] = None
    ) -> bool:
        """
        Run an installer executable
        
        Args:
            installer_path: Path to installer file
            silent: Run in silent mode
            install_args: Additional arguments
            progress_callback: Callback function
        
        Returns:
            True if successful
        """
        if not Path(installer_path).exists():
            print(f"Installer not found: {installer_path}")
            return False
        
        try:
            cmd = [str(installer_path)]
            
            # Add silent flag based on OS
            if silent:
                if self.is_windows:
                    cmd.append('/quiet')
                elif self.is_macos or self.is_linux:
                    cmd.append('--silent')
            
            if install_args:
                cmd.extend(install_args)
            
            if progress_callback:
                progress_callback(f"Starting installation: {installer_path}")
            
            # Run installer
            process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                universal_newlines=True
            )
            
            # Monitor progress
            while process.poll() is None:
                if progress_callback:
                    progress_callback("Installing...")
                import time
                time.sleep(1)
            
            if process.returncode == 0:
                if progress_callback:
                    progress_callback("Installation successful")
                return True
            else:
                _, stderr = process.communicate()
                print(f"Installation failed: {stderr}")
                return False
        
        except Exception as e:
            print(f"Installation error: {e}")
            return False
    
    def install_with_custom_path(
        self,
        installer_path: str,
        install_path: str,
        silent: bool = True
    ) -> bool:
        """
        Install to custom path
        
        Args:
            installer_path: Path to installer
            install_path: Target installation path
            silent: Run silently
        
        Returns:
            True if successful
        """
        if not Path(install_path).parent.exists():
            Path(install_path).parent.mkdir(parents=True, exist_ok=True)
        
        args = []
        
        if self.is_windows:
            # Windows NSIS installer
            args.append(f'/D={install_path}')
        elif self.is_macos:
            # macOS installer
            args.extend(['--choose-dir', install_path])
        elif self.is_linux:
            # Linux installer
            args.extend(['--prefix', install_path])
        
        return self.run_installer(installer_path, silent, args)
    
    def verify_installation(self, tool_name: str, expected_version: Optional[str] = None) -> bool:
        """
        Verify if tool installed correctly
        
        Args:
            tool_name: Name of tool
            expected_version: Expected version string
        
        Returns:
            True if installed and verified
        """
        try:
            result = subprocess.run(
                [tool_name, '--version'],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            if result.returncode == 0:
                if expected_version:
                    return expected_version in result.stdout or expected_version in result.stderr
                return True
            
            return False
        
        except (subprocess.TimeoutExpired, FileNotFoundError):
            return False
    
    def add_to_path(self, directory: str) -> bool:
        """
        Add directory to PATH
        
        Args:
            directory: Directory to add
        
        Returns:
            True if successful
        """
        try:
            if self.is_windows:
                import winreg
                reg = winreg.ConnectRegistry(None, winreg.HKEY_CURRENT_USER)
                key = winreg.OpenKey(reg, r'Environment', 0, winreg.KEY_ALL_ACCESS)
                
                try:
                    current_path = winreg.QueryValueEx(key, 'Path')[0]
                except FileNotFoundError:
                    current_path = ''
                
                if directory not in current_path:
                    new_path = f"{current_path};{directory}" if current_path else directory
                    winreg.SetValueEx(key, 'Path', 0, winreg.REG_EXPAND_SZ, new_path)
                    print(f"✓ Added to PATH: {directory}")
                
                winreg.CloseKey(key)
                return True
            
            elif self.is_linux or self.is_macos:
                # Add to shell profile
                shell_rc = Path.home() / '.bashrc'
                if not shell_rc.exists():
                    shell_rc = Path.home() / '.zshrc'
                
                if shell_rc.exists():
                    with open(shell_rc, 'a') as f:
                        f.write(f'\nexport PATH="{directory}:$PATH"\n')
                    print(f"✓ Added to PATH: {directory}")
                    return True
        
        except Exception as e:
            print(f"Error adding to PATH: {e}")
            return False
    
    def install_python_packages(self, packages: List[str], requirements_file: Optional[str] = None) -> bool:
        """
        Install Python packages using pip
        
        Args:
            packages: List of package names
            requirements_file: Requirements file path
        
        Returns:
            True if successful
        """
        try:
            if requirements_file and Path(requirements_file).exists():
                cmd = [sys.executable, '-m', 'pip', 'install', '-r', requirements_file]
            else:
                cmd = [sys.executable, '-m', 'pip', 'install'] + packages
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                print("✓ Packages installed successfully")
                return True
            else:
                print(f"Installation failed: {result.stderr}")
                return False
        
        except Exception as e:
            print(f"Error installing packages: {e}")
            return False
    
    def setup_venv(self, venv_path: str) -> bool:
        """
        Setup Python virtual environment
        
        Args:
            venv_path: Path for virtual environment
        
        Returns:
            True if successful
        """
        try:
            cmd = [sys.executable, '-m', 'venv', venv_path]
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                print(f"✓ Virtual environment created: {venv_path}")
                return True
            else:
                print(f"Failed to create venv: {result.stderr}")
                return False
        
        except Exception as e:
            print(f"Error creating venv: {e}")
            return False
    
    def get_installation_guide(self, tool_name: str) -> Dict[str, str]:
        """
        Get installation guide for a tool
        
        Args:
            tool_name: Tool name
        
        Returns:
            Dictionary with installation steps
        """
        guides = {
            'python': {
                'windows': 'Run installer and check "Add Python to PATH"',
                'macos': 'brew install python3',
                'linux': 'sudo apt-get install python3'
            },
            'node': {
                'windows': 'Download from nodejs.org and run installer',
                'macos': 'brew install node',
                'linux': 'sudo apt-get install nodejs npm'
            },
            'docker': {
                'windows': 'Download Docker Desktop and run installer',
                'macos': 'brew install docker',
                'linux': 'sudo apt-get install docker.io'
            }
        }
        
        if tool_name in guides:
            os_key = 'windows' if self.is_windows else ('macos' if self.is_macos else 'linux')
            return {
                'tool': tool_name,
                'os': os_key,
                'guide': guides[tool_name].get(os_key, 'Installation guide not available')
            }
        
        return {'error': f'No guide found for {tool_name}'}


if __name__ == "__main__":
    installer = Installer()
    
    # Example: Check installation
    print(f"Python installed: {installer.verify_installation('python')}")
