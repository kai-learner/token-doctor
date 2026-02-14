import click
from datetime import datetime, timedelta
import pytz
from tabulate import tabulate

from .token_manager import TokenManager

def create_token_manager():
    """
    Create and return a TokenManager instance.
    
    :return: TokenManager instance
    """
    return TokenManager()

@click.group()
def main():
    """
    Token Doctor: A comprehensive token management CLI.
    
    Manage, validate, and monitor your tokens securely.
    """
    pass

@main.command()
@click.option('--type', required=True, help='Type of token (e.g., github, jwt)')
@click.option('--token', required=True, help='Token to validate')
def validate(type, token):
    """
    Validate a token.
    
    Checks token existence, format, and expiration.
    """
    try:
        manager = create_token_manager()
        result = manager.validate_token(type, token)
        
        if result['valid']:
            click.secho("Token is valid!", fg='green')
        else:
            click.secho(f"Token invalid: {result.get('reason', 'Unknown reason')}", fg='red')
    except Exception as e:
        click.secho(f"Error validating token: {e}", fg='red')

@main.command()
def list():
    """
    List all stored tokens.
    
    Shows token types with partial token display.
    """
    try:
        manager = create_token_manager()
        tokens = manager.list_tokens()
        
        if not tokens:
            click.echo("No tokens stored.")
            return
        
        # Use tabulate for nice formatting
        headers = ['Token Type', 'Added At', 'Partial Token']
        table_data = [
            [type, info['added_at'], info['token']] 
            for type, info in tokens.items()
        ]
        
        click.echo(tabulate(table_data, headers=headers, tablefmt='grid'))
    except Exception as e:
        click.secho(f"Error listing tokens: {e}", fg='red')

@main.command()
@click.option('--type', required=True, help='Type of token')
@click.option('--token', required=True, help='Token to add')
@click.option('--expires', type=int, help='Days until token expires (optional)')
def add(type, token, expires):
    """
    Add a new token.
    
    Optionally specify expiration in days.
    """
    try:
        manager = create_token_manager()
        
        # Calculate expiration if specified
        expiration = None
        if expires:
            expiration = datetime.now(pytz.utc) + timedelta(days=expires)
        
        manager.add_token(type, token, expiration)
        click.secho(f"Token for {type} added successfully!", fg='green')
    except Exception as e:
        click.secho(f"Error adding token: {e}", fg='red')

@main.command()
@click.option('--type', required=True, help='Type of token to remove')
def remove(type):
    """
    Remove a token by type.
    """
    try:
        manager = create_token_manager()
        manager.remove_token(type)
        click.secho(f"Token for {type} removed successfully!", fg='green')
    except Exception as e:
        click.secho(f"Error removing token: {e}", fg='red')

@main.command()
@click.option('--type', required=True, help='Type of token to check')
def check_expiration(type):
    """
    Check token expiration details.
    """
    try:
        manager = create_token_manager()
        expiration_info = manager.check_token_expiration(type)
        
        if not expiration_info['has_expiration']:
            click.echo("No expiration set for this token.")
            return
        
        if expiration_info['expired']:
            click.secho(f"Token EXPIRED {expiration_info['days_expired']} days ago!", fg='red')
        else:
            click.secho(f"Token will expire in {expiration_info['days_until_expiration']} days", fg='yellow')
        
        click.echo(f"Expiration: {expiration_info['expiration']}")
    except Exception as e:
        click.secho(f"Error checking token expiration: {e}", fg='red')

@main.command()
def interactive():
    """
    Enter interactive token management mode.
    """
    manager = create_token_manager()
    
    while True:
        click.echo("\n--- Token Doctor Interactive Mode ---")
        choice = click.prompt(
            "Choose an action:\n"
            "1. Add Token\n"
            "2. Remove Token\n"
            "3. List Tokens\n"
            "4. Validate Token\n"
            "5. Check Token Expiration\n"
            "6. Exit\n"
            "Enter your choice", 
            type=int
        )
        
        try:
            if choice == 1:
                type = click.prompt("Enter token type")
                token = click.prompt("Enter token")
                expires = click.prompt("Days until expiration (0 for no expiration)", type=int, default=0)
                expiration = datetime.now(pytz.utc) + timedelta(days=expires) if expires > 0 else None
                manager.add_token(type, token, expiration)
                click.secho(f"Token for {type} added successfully!", fg='green')
            
            elif choice == 2:
                type = click.prompt("Enter token type to remove")
                manager.remove_token(type)
                click.secho(f"Token for {type} removed successfully!", fg='green')
            
            elif choice == 3:
                tokens = manager.list_tokens()
                if not tokens:
                    click.echo("No tokens stored.")
                else:
                    headers = ['Token Type', 'Added At', 'Partial Token']
                    table_data = [
                        [type, info['added_at'], info['token']] 
                        for type, info in tokens.items()
                    ]
                    click.echo(tabulate(table_data, headers=headers, tablefmt='grid'))
            
            elif choice == 4:
                type = click.prompt("Enter token type")
                token = click.prompt("Enter token")
                result = manager.validate_token(type, token)
                if result['valid']:
                    click.secho("Token is valid!", fg='green')
                else:
                    click.secho(f"Token invalid: {result.get('reason', 'Unknown reason')}", fg='red')
            
            elif choice == 5:
                type = click.prompt("Enter token type")
                expiration_info = manager.check_token_expiration(type)
                
                if not expiration_info['has_expiration']:
                    click.echo("No expiration set for this token.")
                elif expiration_info['expired']:
                    click.secho(f"Token EXPIRED {expiration_info['days_expired']} days ago!", fg='red')
                else:
                    click.secho(f"Token will expire in {expiration_info['days_until_expiration']} days", fg='yellow')
                click.echo(f"Expiration: {expiration_info['expiration']}")
            
            elif choice == 6:
                click.echo("Exiting Token Doctor Interactive Mode.")
                break
            
            else:
                click.secho("Invalid choice. Please try again.", fg='red')
        
        except Exception as e:
            click.secho(f"Error: {e}", fg='red')

if __name__ == '__main__':
    main()