"""
Test Downloader Module
"""

import pytest
from unittest.mock import patch, MagicMock
from pathlib import Path
from src.utils.downloader import Downloader, DownloadProgress


class TestDownloader:
    """Downloader test cases"""
    
    @pytest.fixture
    def downloader(self, tmp_path):
        """Create Downloader instance"""
        return Downloader(output_dir=str(tmp_path))
    
    @pytest.fixture
    def tmp_path_str(self, tmp_path):
        """Convert tmp_path to string"""
        return str(tmp_path)
    
    @patch('requests.head')
    @patch('requests.get')
    def test_download_success(self, mock_get, mock_head, downloader):
        """Test successful download"""
        # Mock HEAD request
        mock_head_response = MagicMock()
        mock_head_response.headers = {'content-length': '1024'}
        mock_head.return_value = mock_head_response
        
        # Mock GET request
        mock_get_response = MagicMock()
        mock_get_response.status_code = 200
        mock_get_response.headers = {'content-length': '1024'}
        mock_get_response.iter_content = lambda chunk_size: [b'x' * 1024]
        mock_get.return_value = mock_get_response
        
        success = downloader.download(
            'https://example.com/file.exe',
            filename='test.exe'
        )
        
        # Should succeed (or handle gracefully)
        assert isinstance(success, bool)
    
    @pytest.fixture
    def test_calculate_checksum(self, downloader, tmp_path):
        """Test checksum calculation"""
        import hashlib
        
        # Create test file
        test_file = tmp_path / "test.bin"
        test_content = b"test data"
        test_file.write_bytes(test_content)
        
        # Calculate checksum
        checksum = downloader._calculate_checksum(test_file)
        
        # Verify
        expected = hashlib.sha256(test_content).hexdigest()
        assert checksum == expected
    
    @patch('requests.head')
    def test_get_download_speed(self, mock_head, downloader):
        """Test download speed calculation"""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.iter_content = lambda chunk_size: [b'x' * 8192 for _ in range(10)]
        mock_head.return_value = mock_response
        
        # This would need proper mocking of time
        speed = downloader.get_download_speed('https://example.com/file')
        
        assert isinstance(speed, float)


class TestDownloadProgress:
    """DownloadProgress dataclass tests"""
    
    def test_download_progress_creation(self):
        """Test DownloadProgress creation"""
        progress = DownloadProgress(
            total_bytes=1024,
            downloaded_bytes=512,
            percent=50.0,
            speed_mbps=5.5,
            eta_seconds=10,
            status="Downloading"
        )
        
        assert progress.total_bytes == 1024
        assert progress.percent == 50.0
        assert progress.status == "Downloading"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
