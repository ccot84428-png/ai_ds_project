"""
Test Database Module
"""

import pytest
from src.database import DatabaseManager, get_database


class TestDatabaseManager:
    """Database Manager test cases"""
    
    @pytest.fixture
    def db(self):
        """Get database instance"""
        return get_database()
    
    def test_database_singleton(self):
        """Test that DatabaseManager is a singleton"""
        db1 = get_database()
        db2 = get_database()
        
        assert db1 is db2
    
    def test_get_tool_links(self, db):
        """Test getting tool links"""
        links = db.get_tool_links('python')
        
        assert isinstance(links, dict)
        assert 'versions' in links
    
    def test_get_tool_versions(self, db):
        """Test getting tool versions"""
        versions = db.get_tool_versions('python')
        
        assert isinstance(versions, list)
        assert len(versions) > 0
    
    def test_get_latest_version(self, db):
        """Test getting latest version"""
        version = db.get_latest_version('python')
        
        assert isinstance(version, str)
        assert len(version) > 0
    
    def test_get_recommended_version(self, db):
        """Test getting recommended version"""
        version = db.get_recommended_version('python')
        
        assert isinstance(version, str)
        assert len(version) > 0
    
    def test_get_download_link(self, db):
        """Test getting download link"""
        link = db.get_download_link('python', '3.12.0', 'windows_x64')
        
        assert isinstance(link, dict)
    
    def test_get_mirrors_for_region(self, db):
        """Test getting mirrors for region"""
        mirrors = db.get_mirrors_for_region('asia')
        
        assert isinstance(mirrors, list)
        assert len(mirrors) > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
