import pytest
import os
import sys
from datetime import datetime, timedelta

# Add project root to Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from token_doctor.token_manager import TokenManager
from token_doctor.github_validator import GitHubTokenValidator

class TestTokenIntegration:
    def test_full_github_token_workflow(self, mock_github_api, mock_token_data, tmp_path):
        """
        Integration test for full GitHub token management workflow.
        Covers token addition, validation, and lifecycle management.
        """
        # Set up token manager with temporary storage
        storage_path = tmp_path / "tokens.json"
        token_manager = TokenManager(storage_path=str(storage_path))
        github_validator = GitHubTokenValidator()
        
        # Token data from fixture
        token_data = mock_token_data['github']
        
        # 1. Add Token
        add_result = token_manager.add_token(
            'github', 
            token_data['token'], 
            token_data['scopes']
        )
        assert add_result is True, "Token should be added successfully"
        
        # 2. Validate Token via GitHub API
        validation_result = github_validator.validate_token(
            token_data['token'], 
            required_scopes=['repo', 'read:user']
        )
        assert validation_result is True, "Token should be valid via GitHub API"
        
        # 3. Check Token Details
        stored_token = token_manager.get_token('github')
        assert stored_token is not None, "Token should be retrievable"
        assert 'created_at' in stored_token, "Token should have creation timestamp"
        
        # 4. Token Expiration Check
        is_valid = token_manager.is_token_valid('github')
        assert is_valid is True, "Recently created token should be valid"
        
        # 5. Simulate Token Expiration
        # Modify token's expiration to be in the past
        stored_token['expires_at'] = (datetime.now() - timedelta(days=1)).isoformat()
        token_manager._save_tokens()  # Use internal method to save modified data
        
        # Verify expiration handling
        is_valid_after_expiry = token_manager.is_token_valid('github')
        assert is_valid_after_expiry is False, "Expired token should be marked invalid"

    def test_multi_service_token_management(self, mock_token_data, mock_github_api):
        """
        Integration test for managing tokens across multiple services.
        """
        token_manager = TokenManager()
        github_validator = GitHubTokenValidator()
        
        # Add GitHub Token
        github_token_data = mock_token_data['github']
        token_manager.add_token(
            'github', 
            github_token_data['token'], 
            github_token_data['scopes']
        )
        
        # Add a mock secondary service token
        token_manager.add_token(
            'gitlab', 
            'glpat-mockTokenForGitLab123', 
            ['read_repository', 'write_repository']
        )
        
        # Validate GitHub Token
        github_validation = token_manager.validate_token('github')
        assert github_validation is True, "GitHub token should be valid"
        
        # Check Token Existence
        github_token = token_manager.get_token('github')
        gitlab_token = token_manager.get_token('gitlab')
        
        assert github_token is not None, "GitHub token should exist"
        assert gitlab_token is not None, "GitLab token should exist"
        
        # Validate Multiple Token Scopes
        github_scope_check = token_manager.validate_token(
            'github', 
            required_scopes=['repo', 'read:user']
        )
        gitlab_scope_check = token_manager.validate_token(
            'gitlab', 
            required_scopes=['read_repository']
        )
        
        assert github_scope_check is True, "GitHub token should have required scopes"
        assert gitlab_scope_check is True, "GitLab token should have required scopes"