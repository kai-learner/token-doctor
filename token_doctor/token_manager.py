import json
import os
from datetime import datetime, timedelta
import pytz
from cryptography.fernet import Fernet

class TokenManager:
    def __init__(self, storage_path=None):
        """
        Initialize TokenManager with optional custom storage path.
        Encrypts tokens for basic security.
        """
        # Use XDG base directory specification
        if storage_path is None:
            storage_path = os.path.expanduser("~/.config/token-doctor/tokens.encrypted")
        
        # Ensure directory exists
        os.makedirs(os.path.dirname(storage_path), exist_ok=True)
        
        # Encryption key management
        key_path = os.path.expanduser("~/.config/token-doctor/encryption.key")
        if not os.path.exists(key_path):
            # Generate and save encryption key
            key = Fernet.generate_key()
            os.makedirs(os.path.dirname(key_path), exist_ok=True)
            with open(key_path, 'wb') as key_file:
                key_file.write(key)
            os.chmod(key_path, 0o600)  # Restrict permissions
        
        # Read encryption key
        with open(key_path, 'rb') as key_file:
            self.key = key_file.read()
        
        self.fernet = Fernet(self.key)
        self.storage_path = storage_path
        self.tokens = self._load_tokens()

    def _load_tokens(self):
        """
        Load and decrypt tokens from storage.
        """
        if not os.path.exists(self.storage_path):
            return {}
        
        try:
            with open(self.storage_path, 'rb') as f:
                encrypted_data = f.read()
                if not encrypted_data:
                    return {}
                decrypted_data = self.fernet.decrypt(encrypted_data)
                return json.loads(decrypted_data)
        except Exception as e:
            print(f"Error loading tokens: {e}")
            return {}

    def _save_tokens(self):
        """
        Encrypt and save tokens to storage.
        """
        encrypted_data = self.fernet.encrypt(json.dumps(self.tokens).encode())
        with open(self.storage_path, 'wb') as f:
            f.write(encrypted_data)
        os.chmod(self.storage_path, 0o600)  # Restrict permissions

    def add_token(self, token_type, token, expiration=None):
        """
        Add a new token with optional expiration.
        
        :param token_type: Type of token (e.g., 'github', 'jwt')
        :param token: Token string
        :param expiration: Optional expiration datetime
        """
        if not token_type or not token:
            raise ValueError("Token type and token are required")
        
        # Basic token validation (can be extended)
        if len(token) < 10:
            raise ValueError("Token appears to be too short")
        
        self.tokens[token_type] = {
            "token": token,
            "added_at": datetime.now(pytz.utc).isoformat(),
            "expiration": expiration.isoformat() if expiration else None
        }
        
        self._save_tokens()

    def remove_token(self, token_type):
        """
        Remove a token by its type.
        
        :param token_type: Type of token to remove
        """
        if token_type not in self.tokens:
            raise KeyError(f"No token found for type: {token_type}")
        
        del self.tokens[token_type]
        self._save_tokens()

    def get_token(self, token_type):
        """
        Retrieve a token by type.
        
        :param token_type: Type of token to retrieve
        :return: Token details
        """
        if token_type not in self.tokens:
            raise KeyError(f"No token found for type: {token_type}")
        
        return self.tokens[token_type]

    def list_tokens(self):
        """
        List all stored tokens.
        
        :return: Dictionary of tokens
        """
        return {k: {**v, 'token': v['token'][:8] + '...'} for k, v in self.tokens.items()}

    def validate_token(self, token_type, token=None):
        """
        Validate a token. 
        
        :param token_type: Type of token
        :param token: Optional token to validate against stored token
        :return: Validation result
        """
        if token_type not in self.tokens:
            return {"valid": False, "reason": "Token type not found"}
        
        stored_token = self.tokens[token_type]
        
        # If specific token provided, check it matches
        if token and token != stored_token['token']:
            return {"valid": False, "reason": "Token mismatch"}
        
        # Check expiration
        if stored_token['expiration']:
            expiration = datetime.fromisoformat(stored_token['expiration'])
            if datetime.now(pytz.utc) > expiration:
                return {"valid": False, "reason": "Token expired"}
        
        return {"valid": True}

    def check_token_expiration(self, token_type):
        """
        Check token expiration.
        
        :param token_type: Type of token
        :return: Expiration details
        """
        if token_type not in self.tokens:
            raise KeyError(f"No token found for type: {token_type}")
        
        token_info = self.tokens[token_type]
        
        if not token_info['expiration']:
            return {"has_expiration": False, "message": "No expiration set"}
        
        expiration = datetime.fromisoformat(token_info['expiration'])
        now = datetime.now(pytz.utc)
        
        if now > expiration:
            return {
                "has_expiration": True,
                "expired": True,
                "expiration": expiration.isoformat(),
                "days_expired": (now - expiration).days
            }
        
        return {
            "has_expiration": True,
            "expired": False,
            "expiration": expiration.isoformat(),
            "days_until_expiration": (expiration - now).days
        }