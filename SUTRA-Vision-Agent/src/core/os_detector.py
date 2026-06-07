"""
OS Detector Module - System Information Detection
यह module user के system की जानकारी automatically detect करता है
"""

import platform
import struct
import sys
import re
from typing import Dict, Any
from dataclasses import dataclass
from enum import Enum

class OperatingSystem(Enum):
    """Supported Operating Systems"""
    WINDOWS = "windows"
    MACOS = "macos"
    LINUX = "linux"
    WSL = "wsl"
    UNKNOWN = "unknown"

class Architecture(Enum):
    """Supported CPU Architectures"""
    X64 = "x64"
    X86 = "x86"
    ARM64 = "arm64"
    ARM32 = "arm32"
    UNKNOWN = "unknown"

@dataclass
class SystemInfo:
    """System Information Container"""
    os: OperatingSystem
    os_version: str
    architecture: Architecture
    is_64bit: bool
    is_wsl: bool
    python_version: str
    processor: str
    ram_gb: float
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "os": self.os.value,
            "os_version": self.os_version,
            "architecture": self.architecture.value,
            "is_64bit": self.is_64bit,
            "is_wsl": self.is_wsl,
            "python_version": self.python_version,
            "processor": self.processor,
            "ram_gb": self.ram_gb
        }

class OSDetector:
    """OS Detection और System Information के लिए class"""
    
    @staticmethod
    def detect_os() -> OperatingSystem:
        """
        Detect operating system
        Returns: OperatingSystem enum
        """
        system = platform.system()
        
        # Check for WSL
        try:
            with open('/proc/version', 'r') as f:
                if 'microsoft' in f.read().lower():
                    return OperatingSystem.WSL
        except (FileNotFoundError, PermissionError):
            pass
        
        if system == 'Windows':
            return OperatingSystem.WINDOWS
        elif system == 'Darwin':
            return OperatingSystem.MACOS
        elif system == 'Linux':
            return OperatingSystem.LINUX
        else:
            return OperatingSystem.UNKNOWN
    
    @staticmethod
    def detect_architecture() -> Architecture:
        """
        Detect CPU architecture
        Returns: Architecture enum
        """
        machine = platform.machine().lower()
        
        if machine in ['amd64', 'x86_64', 'x64']:
            return Architecture.X64
        elif machine in ['i386', 'i686', 'x86']:
            return Architecture.X86
        elif machine in ['aarch64', 'arm64']:
            return Architecture.ARM64
        elif machine in ['armv7l', 'arm']:
            return Architecture.ARM32
        else:
            return Architecture.UNKNOWN
    
    @staticmethod
    def get_os_version() -> str:
        """
        Get detailed OS version
        Returns: Version string
        """
        try:
            os_type = platform.system()
            version = platform.version()
            release = platform.release()
            
            if os_type == 'Windows':
                # Windows version detection
                import winreg
                try:
                    reg = winreg.ConnectRegistry(None, winreg.HKEY_LOCAL_MACHINE)
                    key = winreg.OpenKey(reg, r'SOFTWARE\Microsoft\Windows NT\CurrentVersion')
                    product_name, _ = winreg.QueryValueEx(key, 'ProductName')
                    return f"{product_name} {release}"
                except Exception:
                    return f"Windows {release}"
            
            elif os_type == 'Darwin':
                # macOS version
                return f"macOS {release}"
            
            elif os_type == 'Linux':
                # Linux version detection
                try:
                    with open('/etc/os-release', 'r') as f:
                        for line in f:
                            if line.startswith('PRETTY_NAME='):
                                return line.split('=')[1].strip().strip('"')
                except FileNotFoundError:
                    return f"Linux {release}"
            
            return f"{os_type} {release}"
        
        except Exception as e:
            return f"Unknown ({str(e)})"
    
    @staticmethod
    def is_wsl() -> bool:
        """Check if running on WSL"""
        try:
            with open('/proc/version', 'r') as f:
                return 'microsoft' in f.read().lower()
        except (FileNotFoundError, PermissionError):
            return False
    
    @staticmethod
    def is_64bit() -> bool:
        """Check if 64-bit system"""
        return struct.calcsize("P") * 8 == 64
    
    @staticmethod
    def get_python_version() -> str:
        """Get Python version"""
        return platform.python_version()
    
    @staticmethod
    def get_processor_info() -> str:
        """Get processor information"""
        try:
            import psutil
            return platform.processor()
        except ImportError:
            return platform.processor()
    
    @staticmethod
    def get_ram_info() -> float:
        """Get total RAM in GB"""
        try:
            import psutil
            return psutil.virtual_memory().total / (1024 ** 3)
        except ImportError:
            # Fallback method
            import os
            try:
                total_memory = os.sysconf('SC_PAGE_SIZE') * os.sysconf('SC_PHYS_PAGES')
                return total_memory / (1024 ** 3)
            except (AttributeError, ValueError):
                return 0.0
    
    @classmethod
    def get_system_info(cls) -> SystemInfo:
        """
        Get complete system information
        Returns: SystemInfo dataclass
        """
        return SystemInfo(
            os=cls.detect_os(),
            os_version=cls.get_os_version(),
            architecture=cls.detect_architecture(),
            is_64bit=cls.is_64bit(),
            is_wsl=cls.is_wsl(),
            python_version=cls.get_python_version(),
            processor=cls.get_processor_info(),
            ram_gb=cls.get_ram_info()
        )
    
    @classmethod
    def get_download_key(cls) -> str:
        """
        Get download key for database lookup
        Format: {os}_{architecture}
        Example: windows_x64, macos_arm64, linux_x64
        """
        os_type = cls.detect_os().value
        arch = cls.detect_architecture().value
        return f"{os_type}_{arch}"


# Debug function
if __name__ == "__main__":
    detector = OSDetector()
    system_info = detector.get_system_info()
    
    print("=== System Information ===")
    for key, value in system_info.to_dict().items():
        print(f"{key}: {value}")
    
    print(f"\nDownload Key: {detector.get_download_key()}")
