"""Test login functionality"""
from app import app, db
from models import User

with app.app_context():
    # Test with admin credentials
    print("Testing login with admin credentials...")
    admin = User.query.filter_by(username='admin').first()
    if admin:
        result = admin.check_password('admin123')
        print(f"Admin password check: {result}")
        print(f"Admin user: {admin.username}, ID: {admin.id}, Role: {admin.role}")
    else:
        print("Admin user not found!")
    
    print("\nTesting login with your credentials...")
    # Test with your credentials
    ayan = User.query.filter_by(username='ayan').first()
    if ayan:
        # Try common passwords to help you remember
        passwords = ['password', 'ayan123', '123456', 'ayan', 'test123']
        for pwd in passwords:
            if ayan.check_password(pwd):
                print(f"✓ Password '{pwd}' works for user ayan!")
                break
        else:
            print("None of the test passwords matched.")
            print("Please remember what password you used during signup.")
        
        print(f"User details: {ayan.username}, Email: {ayan.email}, ID: {ayan.id}, Role: {ayan.role}")
    else:
        print("User 'ayan' not found!")
    
    print("\nAll users in database:")
    all_users = User.query.all()
    for user in all_users:
        print(f"  - {user.username} ({user.email}) - Role: {user.role}")
