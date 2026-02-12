# Token Doctor Test Suite

## Overview
This test suite comprehensively validates the Token Doctor skill's functionality, covering:
- Token validation
- Storage mechanisms
- Expiration checking
- Error handling
- Multi-service token management

## Test Categories
1. **Unit Tests** (`test_token_validation.py`)
   - Token creation
   - Expiration detection
   - Scope validation
   - Error handling
   - Deletion functionality
   - Persistence checks

2. **Integration Tests** (`test_integration.py`)
   - Full token workflow
   - Multi-service token management
   - API validation integration

## Setup
1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run tests:
```bash
pytest
```

## Key Test Scenarios
- Validate token creation
- Check token expiration logic
- Verify scope-based validation
- Test error handling
- Ensure token persistence
- Simulate multi-service token management

## Mocking Strategy
- Uses `requests-mock` to simulate GitHub API responses
- Provides fixtures for consistent test data
- Supports temporary file storage for persistence tests