from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    """User model for authentication"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default='waiter')  # 'admin' or 'waiter'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def set_password(self, password):
        """Hash and set the password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Check if the provided password matches the hash"""
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.username}>'


class Table(db.Model):
    """Restaurant table model"""
    __tablename__ = 'tables'
    
    id = db.Column(db.Integer, primary_key=True)
    table_number = db.Column(db.Integer, unique=True, nullable=False)
    status = db.Column(db.String(20), default='available')  # 'available', 'occupied', 'bill_ready'
    current_total = db.Column(db.Float, default=0.0)
    
    # Relationships
    orders = db.relationship('Order', backref='table', lazy=True, cascade='all, delete-orphan')
    
    def calculate_total(self):
        """Calculate the total bill for this table"""
        total = 0.0
        active_order = self.get_active_order()
        if active_order:
            total = active_order.calculate_total()
        self.current_total = total
        return total
    
    def get_active_order(self):
        """Get the active (not completed) order for this table"""
        return Order.query.filter_by(table_id=self.id, status='active').first()
    
    def __repr__(self):
        return f'<Table {self.table_number}>'


class MenuItem(db.Model):
    """Menu item model"""
    __tablename__ = 'menu_items'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    price = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(50))  # 'appetizer', 'main', 'dessert', 'beverage'
    available = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<MenuItem {self.name}>'


class Order(db.Model):
    """Order model - one active order per table"""
    __tablename__ = 'orders'
    
    id = db.Column(db.Integer, primary_key=True)
    table_id = db.Column(db.Integer, db.ForeignKey('tables.id'), nullable=False)
    status = db.Column(db.String(20), default='active')  # 'active', 'completed'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    items = db.relationship('OrderItem', backref='order', lazy=True, cascade='all, delete-orphan')
    
    def calculate_total(self):
        """Calculate the total for this order"""
        subtotal = sum(item.get_total() for item in self.items)
        return subtotal
    
    def __repr__(self):
        return f'<Order {self.id} - Table {self.table_id}>'


class OrderItem(db.Model):
    """Order item model - individual items in an order"""
    __tablename__ = 'order_items'
    
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('orders.id'), nullable=False)
    menu_item_id = db.Column(db.Integer, db.ForeignKey('menu_items.id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False, default=1)
    price = db.Column(db.Float, nullable=False)  # Store price at time of order
    
    # Relationships
    menu_item = db.relationship('MenuItem', backref='order_items')
    
    def get_total(self):
        """Calculate total for this item"""
        return self.quantity * self.price
    
    def __repr__(self):
        return f'<OrderItem {self.id}>'


class Transaction(db.Model):
    """Transaction history model - completed bills"""
    __tablename__ = 'transactions'
    
    id = db.Column(db.Integer, primary_key=True)
    table_number = db.Column(db.Integer, nullable=False)
    subtotal = db.Column(db.Float, nullable=False)
    tax = db.Column(db.Float, nullable=False)
    service_charge = db.Column(db.Float, nullable=False)
    total = db.Column(db.Float, nullable=False)
    payment_method = db.Column(db.String(50))
    items_json = db.Column(db.Text)  # JSON string of items
    completed_by = db.Column(db.Integer, db.ForeignKey('users.id'))
    completed_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    user = db.relationship('User', backref='transactions')
    
    def __repr__(self):
        return f'<Transaction {self.id} - Table {self.table_number}>'
