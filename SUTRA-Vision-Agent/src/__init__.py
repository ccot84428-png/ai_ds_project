"""
SUTRA Vision Agent - Main Package
"""

__version__ = "1.0.0"
__author__ = "SUTRA Vision Team"
__description__ = "Smart Download & Setup System for Development Tools"

from src.agents import LinkAgent, SetupAgent, VisionAgent
from src.core import OSDetector, LinkValidator, VersionManager
from src.utils import Downloader, Installer, get_logger
from src.database import DatabaseManager, get_database

__all__ = [
    'LinkAgent',
    'SetupAgent',
    'VisionAgent',
    'OSDetector',
    'LinkValidator',
    'VersionManager',
    'Downloader',
    'Installer',
    'DatabaseManager',
    'get_logger',
    'get_database',
]

def main():
    """Main entry point"""
    from src.agents.vision_agent import VisionAgent
    
    agent = VisionAgent()
    agent.start_interactive_setup()


if __name__ == "__main__":
    main()
