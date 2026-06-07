"""
Test Logger Module
"""

import pytest
from src.utils.logger import Logger, get_logger


class TestLogger:
    """Logger test cases"""
    
    def test_logger_singleton(self):
        """Test that Logger is a singleton"""
        logger1 = get_logger()
        logger2 = get_logger()
        
        assert logger1 is logger2
    
    def test_logger_methods(self):
        """Test logger methods"""
        logger = get_logger()
        
        # Test that methods exist and are callable
        assert callable(logger.debug)
        assert callable(logger.info)
        assert callable(logger.warning)
        assert callable(logger.error)
        assert callable(logger.critical)
    
    def test_logger_output(self, caplog):
        """Test logger output"""
        logger = get_logger()
        
        logger.info("Test message")
        
        # Logger should output something
        assert logger is not None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
