import pytest
import os
import sys
import json
from datetime import datetime, timedelta

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

@pytest.fixture
def mock_token_data():
    """Fixture providing sample token data for testing."""
    return {
        'github': {
            'token': 'ghp_testTokenForUnitTesting123456',
            'created_at': datetime.now().isoformat(),
            'expires_at': (datetime.now() + timedelta(days=90)).isoformat(),
            'scopes': ['repo', 'read:user']
        }
    }

@pytest.fixture
def mock_github_api(requests_mock):
    """Fixture to mock GitHub API responses."""
    def mock_token_validation(request, context):
        # Simulate a successful token validation response
        context.status_code = 200
        return {
            'id': 12345,
            'url': 'https://api.github.com/authorizations/12345',
            'scopes': ['repo', 'read:user'],
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat()
        }
    
    requests_mock.get('https://api.github.com/user', json={'login': 'test-user'})
    requests_mock.post('https://api.github.com/authorizations', json=mock_token_validation)
    
    return requests_mock