"""Reset password for a user"""
from app import app, db
from models import User
import sys

def reset_password(username, new_password):
    with app.app_context():
        user = User.query.filter_by(username=username).first()
        if user:
            user.set_password(new_password)
            db.session.commit()
            print(f"✓ Password reset successfully for user '{username}'")
            print(f"  New password: {new_password}")
            return True
        else:
            print(f"✗ User '{username}' not found!")
            return False

if __name__ == '__main__':
    # Reset password for ayan user
    username = 'ayan'
    new_password = 'ayan123'  # You can change this
    
    print(f"Resetting password for user '{username}'...")
    reset_password(username, new_password)
    
    print(f"\nYou can now login with:")
    print(f"  Username: {username}")
    print(f"  Password: {new_password}")
