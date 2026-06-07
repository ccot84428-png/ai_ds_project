"""
Test Link Validator Module
"""

import pytest
from unittest.mock import patch, MagicMock
from src.core.link_validator import LinkValidator, LinkStatus


class TestLinkValidator:
    """Link Validator test cases"""
    
    @pytest.fixture
    def validator(self):
        """Create LinkValidator instance"""
        return LinkValidator(cache_duration=3600)
    
    @patch('requests.head')
    def test_check_link_alive(self, mock_head, validator):
        """Test checking alive link"""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.headers = {'content-length': '1024'}
        mock_head.return_value = mock_response
        
        status = validator.check_link('https://example.com/file.exe')
        
        assert status.is_alive == True
        assert status.status_code == 200
        assert status.file_size == 1024
    
    @patch('requests.head')
    def test_check_link_dead(self, mock_head, validator):
        """Test checking dead link"""
        mock_response = MagicMock()
        mock_response.status_code = 404
        mock_head.return_value = mock_response
        
        status = validator.check_link('https://example.com/missing.exe')
        
        assert status.is_alive == False
        assert status.status_code == 404
    
    @patch('requests.head')
    def test_find_working_mirror(self, mock_head, validator):
        """Test finding working mirror"""
        def mock_head_side_effect(*args, **kwargs):
            response = MagicMock()
            url = args[0]
            response.status_code = 200 if 'mirror1' in url else 404
            response.headers = {}
            return response
        
        mock_head.side_effect = mock_head_side_effect
        
        mirrors = [
            'https://example.com/file.exe',
            'https://mirror1.com/file.exe',
            'https://mirror2.com/file.exe'
        ]
        
        working = validator.find_working_mirror(mirrors)
        assert 'mirror1' in working or working is None
    
    def test_validate_checksum_success(self, validator, tmp_path):
        """Test checksum validation success"""
        import hashlib
        
        # Create test file
        test_file = tmp_path / "test.txt"
        test_content = b"test content"
        test_file.write_bytes(test_content)
        
        # Calculate checksum
        checksum = hashlib.sha256(test_content).hexdigest()
        
        # Validate
        result = validator.validate_checksum(str(test_file), checksum)
        assert result == True
    
    def test_validate_checksum_fail(self, validator, tmp_path):
        """Test checksum validation failure"""
        test_file = tmp_path / "test.txt"
        test_file.write_bytes(b"test")
        
        result = validator.validate_checksum(str(test_file), "wrong_checksum")
        assert result == False


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
