from app import app, db
from models import User, Table, MenuItem
from config import Config
import os

def init_database():
    """Initialize the database with sample data"""
    
    # Ensure instance folder exists
    instance_path = os.path.join(os.path.dirname(__file__), 'instance')
    if not os.path.exists(instance_path):
        os.makedirs(instance_path)
    
    with app.app_context():
        # Drop all tables and recreate
        print("Creating database tables...")
        db.drop_all()
        db.create_all()
        
        # Create admin user
        print("Creating admin user...")
        admin = User(username='admin', email='admin@restaurant.com', role='admin')
        admin.set_password('admin123')
        db.session.add(admin)
        
        # Create waiter user
        print("Creating waiter user...")
        waiter = User(username='waiter', email='waiter@restaurant.com', role='waiter')
        waiter.set_password('waiter123')
        db.session.add(waiter)
        
        # Create tables
        print(f"Creating {Config.NUMBER_OF_TABLES} restaurant tables...")
        for i in range(1, Config.NUMBER_OF_TABLES + 1):
            table = Table(table_number=i, status='available')
            db.session.add(table)
        
        # Create sample menu items
        print("Creating sample menu items...")
        menu_items = [
            # Appetizers
            MenuItem(name='Spring Rolls', description='Crispy vegetable rolls', price=6.99, category='appetizer'),
            MenuItem(name='Chicken Wings', description='Spicy buffalo wings', price=8.99, category='appetizer'),
            MenuItem(name='Mozzarella Sticks', description='Fried cheese sticks', price=7.49, category='appetizer'),
            MenuItem(name='Bruschetta', description='Tomato and basil on toast', price=5.99, category='appetizer'),
            
            # Main Course
            MenuItem(name='Grilled Chicken', description='Herb marinated chicken breast', price=15.99, category='main'),
            MenuItem(name='Ribeye Steak', description='12oz premium ribeye', price=24.99, category='main'),
            MenuItem(name='Salmon Fillet', description='Grilled Atlantic salmon', price=18.99, category='main'),
            MenuItem(name='Pasta Carbonara', description='Creamy bacon pasta', price=13.99, category='main'),
            MenuItem(name='Vegetable Stir Fry', description='Mixed vegetables with sauce', price=11.99, category='main'),
            MenuItem(name='Margherita Pizza', description='Classic tomato and mozzarella', price=12.99, category='main'),
            MenuItem(name='Beef Burger', description='Angus beef with fries', price=14.49, category='main'),
            
            # Desserts
            MenuItem(name='Chocolate Cake', description='Rich chocolate layer cake', price=6.99, category='dessert'),
            MenuItem(name='Tiramisu', description='Italian coffee dessert', price=7.49, category='dessert'),
            MenuItem(name='Ice Cream Sundae', description='Vanilla with toppings', price=5.49, category='dessert'),
            MenuItem(name='Cheesecake', description='New York style', price=6.49, category='dessert'),
            
            # Beverages
            MenuItem(name='Coca Cola', description='330ml can', price=2.49, category='beverage'),
            MenuItem(name='Fresh Orange Juice', description='Freshly squeezed', price=3.99, category='beverage'),
            MenuItem(name='Coffee', description='Freshly brewed', price=2.99, category='beverage'),
            MenuItem(name='Iced Tea', description='Lemon flavored', price=2.49, category='beverage'),
            MenuItem(name='Mineral Water', description='500ml bottle', price=1.99, category='beverage'),
        ]
        
        for item in menu_items:
            db.session.add(item)
        
        # Commit all changes
        db.session.commit()
        
        print("\n" + "="*50)
        print("Database initialized successfully!")
        print("="*50)
        print("\nDefault Accounts:")
        print("-"*50)
        print("Admin Account:")
        print("  Username: admin")
        print("  Password: admin123")
        print("\nWaiter Account:")
        print("  Username: waiter")
        print("  Password: waiter123")
        print("-"*50)
        print(f"\nRestaurant Tables: {Config.NUMBER_OF_TABLES}")
        print(f"Menu Items: {len(menu_items)}")
        print("\nYou can now run the application with: python app.py")
        print("="*50)

if __name__ == '__main__':
    init_database()
