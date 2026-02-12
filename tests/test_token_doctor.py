"""
Unit tests for Token Doctor.
"""
import pytest
import jwt
from token_doctor.core import TokenDoctor
from datetime import datetime, timedelta

def test_token_validation():
    # Test valid token
    valid_token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.dozjgNryP4J3jVmNHl0w5N_XgL0n3I9PlFUMvWZ3JKQ"
    doctor = TokenDoctor(valid_token)
    result = doctor.validate()
    assert result['is_valid'] is True
    assert len(result['issues']) == 0

    # Test invalid token
    invalid_token = "short"
    doctor = TokenDoctor(invalid_token)
    result = doctor.validate()
    assert result['is_valid'] is False
    assert len(result['issues']) > 0

def test_security_scan():
    # Create a valid JWT token
    payload = {
        'sub': '1234567890',
        'exp': datetime.now() + timedelta(hours=1)
    }
    valid_token = jwt.encode(payload, 'secret', algorithm='HS256')
    
    doctor = TokenDoctor(valid_token)
    security_report = doctor.security_scan()
    assert security_report['is_secure'] is True
    
    # Create an expired token
    expired_payload = {
        'sub': '1234567890',
        'exp': datetime.now() - timedelta(hours=1)
    }
    expired_token = jwt.encode(expired_payload, 'secret', algorithm='HS256')
    
    doctor = TokenDoctor(expired_token)
    security_report = doctor.security_scan()
    assert security_report['is_secure'] is False
    assert "Token has expired" in security_report['issues']