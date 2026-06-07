"""
Test Version Manager Module
"""

import pytest
from unittest.mock import patch
from src.core.version_manager import VersionManager, InstalledVersion


class TestVersionManager:
    """Version Manager test cases"""
    
    @pytest.fixture
    def manager(self):
        """Create VersionManager instance"""
        return VersionManager()
    
    @patch('subprocess.check_output')
    def test_get_installed_version(self, mock_output, manager):
        """Test getting installed version"""
        mock_output.return_value = "Python 3.11.0\n"
        
        version = manager.get_installed_version('python')
        
        assert version == "3.11.0"
    
    @patch('subprocess.check_output')
    def test_get_installed_version_not_found(self, mock_subprocess, manager):
        """Test when tool not installed"""
        mock_subprocess.side_effect = FileNotFoundError()
        
        version = manager.get_installed_version('nonexistent')
        
        assert version is None
    
    def test_is_version_outdated_true(self, manager):
        """Test version outdated detection"""
        is_outdated = manager.is_version_outdated("3.10.0", "3.11.0")
        assert is_outdated == True
    
    def test_is_version_outdated_false(self, manager):
        """Test version not outdated"""
        is_outdated = manager.is_version_outdated("3.12.0", "3.11.0")
        assert is_outdated == False
    
    def test_compare_versions(self, manager):
        """Test version comparison"""
        assert manager.compare_versions("3.10.0", "3.11.0") == -1
        assert manager.compare_versions("3.11.0", "3.11.0") == 0
        assert manager.compare_versions("3.12.0", "3.11.0") == 1
    
    def test_get_major_minor_version(self, manager):
        """Test major/minor version extraction"""
        major, minor = manager.get_major_minor_version("3.11.5")
        assert major == 3
        assert minor == 11
    
    def test_version_supports_feature(self, manager):
        """Test feature support detection"""
        supports = manager.version_supports_feature("3.12.0", "3.10.0")
        assert supports == True
        
        supports = manager.version_supports_feature("3.9.0", "3.10.0")
        assert supports == False


class TestInstalledVersion:
    """InstalledVersion dataclass tests"""
    
    def test_installed_version_creation(self):
        """Test InstalledVersion creation"""
        version = InstalledVersion(
            tool_name="python",
            installed_version="3.11.0",
            latest_version="3.12.0",
            is_outdated=True,
            upgrade_available=True,
            installation_path="/usr/bin/python"
        )
        
        assert version.tool_name == "python"
        assert version.installed_version == "3.11.0"
        assert version.is_outdated == True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
