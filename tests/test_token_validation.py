import pytest
import os
import json
from datetime import datetime, timedelta
from token_doctor.token_manager import TokenManager

class TestTokenValidation:
    def test_token_creation(self, mock_token_data):
        """Test token creation with valid data."""
        token_manager = TokenManager()
        token_data = mock_token_data['github']
        
        # Add token
        result = token_manager.add_token('github', 
                                         token_data['token'], 
                                         token_data['scopes'])
        
        assert result is True, "Token should be added successfully"
        
        # Retrieve and verify token details
        stored_token = token_manager.get_token('github')
        assert stored_token is not None, "Token should be retrievable"
        assert stored_token['token'] == token_data['token'], "Stored token should match input"
        assert set(stored_token['scopes']) == set(token_data['scopes']), "Scopes should match"

    def test_token_expiration(self, mock_token_data):
        """Test token expiration detection."""
        token_manager = TokenManager()
        
        # Add a recently created token
        recent_token = mock_token_data['github'].copy()
        recent_token['expires_at'] = (datetime.now() + timedelta(days=30)).isoformat()
        token_manager.add_token('github', 
                                recent_token['token'], 
                                recent_token['scopes'])
        
        # Add an expired token
        expired_token = mock_token_data['github'].copy()
        expired_token['expires_at'] = (datetime.now() - timedelta(days=1)).isoformat()
        token_manager.add_token('expired_github', 
                                expired_token['token'], 
                                expired_token['scopes'])
        
        # Check token status
        assert token_manager.is_token_valid('github') is True, "Recent token should be valid"
        assert token_manager.is_token_valid('expired_github') is False, "Expired token should be invalid"

    def test_token_scope_validation(self, mock_token_data, mock_github_api):
        """Test token scope validation."""
        token_manager = TokenManager()
        token_data = mock_token_data['github']
        
        # Add token with specific scopes
        token_manager.add_token('github', 
                                token_data['token'], 
                                ['repo', 'read:user'])
        
        # Validate token scopes
        result = token_manager.validate_token('github')
        assert result is True, "Token with correct scopes should validate"
        
        # Try with insufficient scopes
        insufficient_scopes_result = token_manager.validate_token('github', required_scopes=['admin:org'])
        assert insufficient_scopes_result is False, "Token with insufficient scopes should fail validation"

    def test_token_error_handling(self):
        """Test error handling for token operations."""
        token_manager = TokenManager()
        
        # Test retrieving non-existent token
        with pytest.raises(KeyError, match="Token for service 'nonexistent' not found"):
            token_manager.get_token('nonexistent')
        
        # Test adding duplicate token
        token_manager.add_token('github', 'test_token_1', ['repo'])
        with pytest.raises(ValueError, match="Token for github already exists"):
            token_manager.add_token('github', 'test_token_2', ['read:user'])

    def test_token_deletion(self, mock_token_data):
        """Test token deletion functionality."""
        token_manager = TokenManager()
        token_data = mock_token_data['github']
        
        # Add token
        token_manager.add_token('github', 
                                token_data['token'], 
                                token_data['scopes'])
        
        # Delete token
        result = token_manager.delete_token('github')
        assert result is True, "Token should be deleted successfully"
        
        # Verify token is removed
        with pytest.raises(KeyError):
            token_manager.get_token('github')

    def test_token_persistence(self, mock_token_data, tmp_path):
        """Test token storage and retrieval persistence."""
        # Set a custom storage path for this test
        storage_path = tmp_path / "tokens.json"
        
        # First token manager - add token
        token_manager1 = TokenManager(storage_path=str(storage_path))
        token_data = mock_token_data['github']
        token_manager1.add_token('github', 
                                 token_data['token'], 
                                 token_data['scopes'])
        
        # Second token manager - load from same storage
        token_manager2 = TokenManager(storage_path=str(storage_path))
        retrieved_token = token_manager2.get_token('github')
        
        assert retrieved_token is not None, "Token should be persisted and retrievable"
        assert retrieved_token['token'] == token_data['token'], "Persisted token should match original"