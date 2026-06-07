"""
Test OS Detector Module
"""

import pytest
from src.core.os_detector import OSDetector, OperatingSystem, Architecture, SystemInfo


class TestOSDetector:
    """OS Detector test cases"""
    
    @pytest.fixture
    def detector(self):
        """Create OSDetector instance"""
        return OSDetector()
    
    def test_detect_os(self, detector):
        """Test OS detection"""
        os_type = detector.detect_os()
        assert os_type in [OperatingSystem.WINDOWS, OperatingSystem.MACOS, 
                          OperatingSystem.LINUX, OperatingSystem.WSL]
    
    def test_detect_architecture(self, detector):
        """Test architecture detection"""
        arch = detector.detect_architecture()
        assert arch in [Architecture.X64, Architecture.X86, 
                       Architecture.ARM64, Architecture.ARM32]
    
    def test_is_64bit(self, detector):
        """Test 64-bit detection"""
        is_64bit = detector.is_64bit()
        assert isinstance(is_64bit, bool)
    
    def test_get_python_version(self, detector):
        """Test Python version retrieval"""
        version = detector.get_python_version()
        assert version is not None
        assert len(version) > 0
        assert '.' in version  # Format: X.Y.Z
    
    def test_get_system_info(self, detector):
        """Test complete system info"""
        system_info = detector.get_system_info()
        assert isinstance(system_info, SystemInfo)
        assert system_info.os is not None
        assert system_info.architecture is not None
        assert system_info.python_version is not None
    
    def test_get_download_key(self, detector):
        """Test download key generation"""
        key = detector.get_download_key()
        assert isinstance(key, str)
        assert '_' in key  # Format: os_arch
        parts = key.split('_')
        assert len(parts) == 2


class TestSystemInfo:
    """SystemInfo dataclass tests"""
    
    def test_to_dict(self):
        """Test SystemInfo to dictionary conversion"""
        info = SystemInfo(
            os=OperatingSystem.WINDOWS,
            os_version="Windows 11",
            architecture=Architecture.X64,
            is_64bit=True,
            is_wsl=False,
            python_version="3.11.0",
            processor="Intel i7",
            ram_gb=16.0
        )
        
        data = info.to_dict()
        assert isinstance(data, dict)
        assert data['os'] == 'windows'
        assert data['architecture'] == 'x64'
        assert data['ram_gb'] == 16.0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
