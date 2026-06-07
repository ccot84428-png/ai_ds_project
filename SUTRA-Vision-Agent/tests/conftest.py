"""
Conftest - Pytest configuration
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

import pytest


@pytest.fixture(scope="session")
def test_data():
    """Provide test data"""
    return {
        'tools': ['python', 'node', 'git', 'docker'],
        'versions': {
            'python': '3.12.0',
            'node': '20.10.0',
            'git': '2.42.0',
            'docker': '24.0.0'
        }
    }
