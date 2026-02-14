import pytest
from datetime import datetime, timedelta
import pytz
import os

from token_doctor.token_manager import TokenManager

def test_add_and_retrieve_token():
    # Use a unique file for each test to avoid interference
    test_storage_path = os.path.expanduser("~/.config/token-doctor/test_tokens.encrypted")
    
    manager = TokenManager(storage_path=test_storage_path)
    
    # Add a token
    expiration = datetime.now(pytz.utc) + timedelta(days=30)
    manager.add_token('github', 'test_token_123', expiration)
    
    # Retrieve the token
    token_info = manager.get_token('github')
    
    assert token_info['token'] == 'test_token_123'
    assert token_info['expiration'] is not None

def test_token_validation():
    test_storage_path = os.path.expanduser("~/.config/token-doctor/test_tokens_validation.encrypted")
    
    manager = TokenManager(storage_path=test_storage_path)
    
    # Add a non-expired token
    expiration = datetime.now(pytz.utc) + timedelta(days=30)
    manager.add_token('github', 'test_token_456', expiration)
    
    # Validate token
    validation = manager.validate_token('github', 'test_token_456')
    assert validation['valid'] is True
    
    # Validate with incorrect token
    validation = manager.validate_token('github', 'wrong_token')
    assert validation['valid'] is False

def test_token_expiration():
    test_storage_path = os.path.expanduser("~/.config/token-doctor/test_tokens_expiration.encrypted")
    
    manager = TokenManager(storage_path=test_storage_path)
    
    # Add an expired token
    expired_expiration = datetime.now(pytz.utc) - timedelta(days=1)
    manager.add_token('jwt', 'expired_token_789', expired_expiration)
    
    # Check expiration
    expiration_info = manager.check_token_expiration('jwt')
    assert expiration_info['expired'] is True
    assert expiration_info['days_expired'] >= 1

def test_list_tokens():
    test_storage_path = os.path.expanduser("~/.config/token-doctor/test_tokens_list.encrypted")
    
    manager = TokenManager(storage_path=test_storage_path)
    
    # Add multiple tokens
    manager.add_token('github', 'github_token_123')
    manager.add_token('jwt', 'jwt_token_456')
    
    # List tokens
    tokens = manager.list_tokens()
    assert len(tokens) == 2
    assert 'github' in tokens
    assert 'jwt' in tokens
    # Ensure tokens are partially hidden
    assert tokens['github']['token'].endswith('...')