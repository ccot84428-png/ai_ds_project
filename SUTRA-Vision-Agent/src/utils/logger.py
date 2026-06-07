"""
Logger Module - Logging और Debugging के लिए
सभी operations को log करता है
"""

import logging
import sys
from pathlib import Path
from datetime import datetime
from typing import Optional

class ColoredFormatter(logging.Formatter):
    """Custom formatter with colors"""
    
    COLORS = {
        'DEBUG': '\033[36m',      # Cyan
        'INFO': '\033[32m',       # Green
        'WARNING': '\033[33m',    # Yellow
        'ERROR': '\033[31m',      # Red
        'CRITICAL': '\033[35m',   # Magenta
    }
    RESET = '\033[0m'
    
    def format(self, record):
        log_color = self.COLORS.get(record.levelname, self.RESET)
        record.levelname = f"{log_color}{record.levelname}{self.RESET}"
        return super().format(record)

class Logger:
    """Logger wrapper class"""
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Logger, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        
        self._initialized = True
        self.logger = logging.getLogger('SUTRA-Vision-Agent')
        self.logger.setLevel(logging.DEBUG)
        
        # Create logs directory
        log_dir = Path('logs')
        log_dir.mkdir(exist_ok=True)
        
        # Console handler (INFO level)
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        console_formatter = ColoredFormatter(
            '%(asctime)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        console_handler.setFormatter(console_formatter)
        
        # File handler (DEBUG level)
        log_file = log_dir / f"sutra_vision_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.DEBUG)
        file_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(file_formatter)
        
        # Add handlers
        self.logger.addHandler(console_handler)
        self.logger.addHandler(file_handler)
    
    def debug(self, message: str):
        """Debug level logging"""
        self.logger.debug(message)
    
    def info(self, message: str):
        """Info level logging"""
        self.logger.info(message)
    
    def warning(self, message: str):
        """Warning level logging"""
        self.logger.warning(message)
    
    def error(self, message: str):
        """Error level logging"""
        self.logger.error(message)
    
    def critical(self, message: str):
        """Critical level logging"""
        self.logger.critical(message)
    
    def section(self, title: str):
        """Log section header"""
        separator = "=" * 60
        self.info(f"\n{separator}")
        self.info(f"  {title}")
        self.info(f"{separator}\n")


# Global logger instance
def get_logger() -> Logger:
    """Get logger instance"""
    return Logger()


if __name__ == "__main__":
    logger = get_logger()
    
    logger.section("Testing Logger")
    logger.debug("यह एक debug message है")
    logger.info("यह एक info message है")
    logger.warning("यह एक warning है")
    logger.error("यह एक error है")
    logger.critical("यह critical है")
