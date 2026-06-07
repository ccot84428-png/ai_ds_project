"""
Test API Handlers
"""

import pytest
from fastapi.testclient import TestClient
from src.api.routes import app


class TestAPIHandlers:
    """API handler test cases"""
    
    @pytest.fixture
    def client(self):
        """Create TestClient"""
        return TestClient(app)
    
    def test_health_check(self, client):
        """Test health check endpoint"""
        response = client.get("/health")
        
        assert response.status_code == 200
        data = response.json()
        assert data['status'] == 'healthy'
    
    def test_list_tools(self, client):
        """Test list tools endpoint"""
        response = client.get("/api/tools")
        
        assert response.status_code == 200
        data = response.json()
        assert 'tools' in data
        assert 'count' in data
    
    def test_detect_system(self, client):
        """Test system detection endpoint"""
        response = client.get("/api/system/detect")
        
        assert response.status_code == 200
        data = response.json()
        assert 'os' in data
        assert 'architecture' in data
    
    def test_get_tool_details(self, client):
        """Test tool details endpoint"""
        response = client.get("/api/tools/python")
        
        assert response.status_code == 200
        data = response.json()
        assert data['name'] == 'python'
        assert 'latest_version' in data
    
    def test_recommend_setup(self, client):
        """Test setup recommendation"""
        response = client.get("/api/setup/recommend?use_case=general")
        
        assert response.status_code == 200
        data = response.json()
        assert 'recommended_tools' in data


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
