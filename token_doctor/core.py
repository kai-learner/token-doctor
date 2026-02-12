"""
Core functionality for Token Doctor.
"""
import jwt
import re
from datetime import datetime

class TokenDoctor:
    def __init__(self, token):
        """
        Initialize TokenDoctor with a token.
        
        :param token: Token string to analyze
        """
        self.token = token
        self.issues = []

    def validate(self):
        """
        Validate token format and basic integrity.
        
        :return: Validation result object
        """
        result = {
            'is_valid': True,
            'issues': []
        }

        # Basic token length check
        if len(self.token) < 10:
            result['is_valid'] = False
            result['issues'].append("Token too short")

        # Check for common token patterns
        if not re.match(r'^[A-Za-z0-9\-._~+/]+={0,2}$', self.token):
            result['is_valid'] = False
            result['issues'].append("Invalid token characters")

        self.issues = result['issues']
        return result

    def security_scan(self):
        """
        Perform a comprehensive security scan on the token.
        
        :return: Security report
        """
        try:
            # Attempt JWT decoding (if applicable)
            decoded = jwt.decode(self.token, options={"verify_signature": False})
            
            # Check expiration
            if 'exp' in decoded:
                exp_time = datetime.fromtimestamp(decoded['exp'])
                if exp_time < datetime.now():
                    self.issues.append("Token has expired")

            return {
                'is_secure': len(self.issues) == 0,
                'issues': self.issues
            }
        except jwt.DecodeError:
            return {
                'is_secure': False,
                'issues': ["Unable to decode token"]
            }