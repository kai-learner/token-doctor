"""
Command-line interface for Token Doctor.
"""
import argparse
import sys
from .core import TokenDoctor

def main():
    """
    Main CLI entry point for Token Doctor.
    """
    parser = argparse.ArgumentParser(description="Token Doctor: Token Validation Utility")
    parser.add_argument('token', help='Token to validate')
    parser.add_argument('--security', action='store_true', 
                        help='Perform advanced security scan')
    
    args = parser.parse_args()

    doctor = TokenDoctor(args.token)
    
    # Basic validation
    validation = doctor.validate()
    
    print("Token Validation Report:")
    print(f"Valid: {validation['is_valid']}")
    
    if not validation['is_valid']:
        print("Validation Issues:")
        for issue in validation['issues']:
            print(f"  - {issue}")
    
    # Optional security scan
    if args.security:
        security_report = doctor.security_scan()
        print("\nSecurity Scan:")
        print(f"Secure: {security_report['is_secure']}")
        
        if not security_report['is_secure']:
            print("Security Issues:")
            for issue in security_report['issues']:
                print(f"  - {issue}")
    
    sys.exit(0 if validation['is_valid'] else 1)

if __name__ == '__main__':
    main()