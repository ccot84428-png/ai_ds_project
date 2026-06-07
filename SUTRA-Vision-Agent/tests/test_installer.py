"""
Test Installer Module
"""

import pytest
from unittest.mock import patch, MagicMock
from src.utils.installer import Installer


class TestInstaller:
    """Installer test cases"""
    
    @pytest.fixture
    def installer(self):
        """Create Installer instance"""
        return Installer()
    
    @patch('subprocess.run')
    def test_verify_installation_success(self, mock_run, installer):
        """Test successful installation verification"""
        mock_result = MagicMock()
        mock_result.returncode = 0
        mock_result.stdout = "Python 3.11.0"
        mock_run.return_value = mock_result
        
        result = installer.verify_installation('python', '3.11.0')
        
        assert result == True
    
    @patch('subprocess.run')
    def test_verify_installation_failure(self, mock_run, installer):
        """Test failed installation verification"""
        mock_run.side_effect = FileNotFoundError()
        
        result = installer.verify_installation('nonexistent')
        
        assert result == False
    
    def test_get_installation_guide(self, installer):
        """Test installation guide retrieval"""
        guide = installer.get_installation_guide('python')
        
        assert 'tool' in guide
        assert guide['tool'] == 'python'
        assert 'guide' in guide


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
