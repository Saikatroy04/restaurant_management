from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, session, send_file
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models import db, User, Table, MenuItem, Order, OrderItem, Transaction
from config import Config
from functools import wraps
import json
import os
from datetime import datetime
from io import BytesIO
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch

app = Flask(__name__)
app.config.from_object(Config)

# Additional session configuration
app.config['SESSION_COOKIE_NAME'] = 'restaurant_session'
app.config['SESSION_COOKIE_DOMAIN'] = None
app.config['SESSION_COOKIE_PATH'] = '/'

# Ensure instance folder exists
instance_path = os.path.join(os.path.dirname(__file__), 'instance')
if not os.path.exists(instance_path):
    os.makedirs(instance_path)

# Initialize extensions
db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Please login to access this page.'
login_manager.login_message_category = 'info'

# Session configuration
app.config['SESSION_TYPE'] = 'filesystem'

@login_manager.user_loader
def load_user(user_id):
    try:
        user = db.session.get(User, int(user_id))
        if user:
            print(f"User loader: Successfully loaded user {user.username} (ID: {user_id})")
        else:
            print(f"User loader: No user found with ID: {user_id}")
        return user
    except Exception as e:
        print(f"User loader ERROR: {e}")
        return None

# Role-based access decorator
def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != 'admin':
            flash('You need admin privileges to access this page.', 'danger')
            return redirect(url_for('select_table'))
        return f(*args, **kwargs)
    return decorated_function

# ============= Authentication Routes =============

@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('select_table'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('select_table'))
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        if not username or not password:
            flash('Please enter both username and password.', 'danger')
            return render_template('login.html')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            # Login the user
            login_result = login_user(user, remember=True)
            if not login_result:
                print(f"ERROR: login_user returned False for user {username}")
                flash('Login failed. Please try again.', 'danger')
                return render_template('login.html')
            
            # Make session permanent
            session.permanent = True
            session.modified = True
            
            print(f"SUCCESS: User {username} (ID: {user.id}) logged in successfully")
            print(f"Session authenticated: {current_user.is_authenticated}")
            print(f"Current user: {current_user.username if current_user.is_authenticated else 'None'}")
            
            flash(f'Welcome back, {user.username}!', 'success')
            
            # Get the next page to redirect to
            next_page = request.args.get('next')
            if next_page:
                return redirect(next_page)
            return redirect(url_for('select_table'))
        else:
            print(f"FAILED: Invalid login attempt for username: {username}")
            flash('Invalid username or password. Please try again.', 'danger')
    
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if current_user.is_authenticated:
        return redirect(url_for('select_table'))
    
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        
        # Validation
        if not username or not email or not password:
            flash('All fields are required.', 'danger')
            return render_template('signup.html')
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long.', 'danger')
            return render_template('signup.html')
        
        if password != confirm_password:
            flash('Passwords do not match.', 'danger')
            return render_template('signup.html')
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists. Please choose another.', 'danger')
            return render_template('signup.html')
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered. Please use another email.', 'danger')
            return render_template('signup.html')
        
        # Create new user
        try:
            new_user = User(username=username, email=email, role='waiter')
            new_user.set_password(password)
            db.session.add(new_user)
            db.session.commit()
            
            flash('Account created successfully! Please login with your credentials.', 'success')
            return redirect(url_for('login'))
        except Exception as e:
            db.session.rollback()
            flash('An error occurred. Please try again.', 'danger')
            return render_template('signup.html')
    
    return render_template('signup.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))

# ============= Table Selection & Management Routes =============

@app.route('/select-table')
@login_required
def select_table():
    """Show table selection page after login"""
    tables = Table.query.order_by(Table.table_number).all()
    
    # Calculate totals for each table
    for table in tables:
        table.calculate_total()
    
    db.session.commit()
    
    return render_template('select_table.html', tables=tables)

# ============= Dashboard Routes =============

@app.route('/dashboard')
@login_required
def dashboard():
    tables = Table.query.order_by(Table.table_number).all()
    
    # Calculate totals for each table
    for table in tables:
        table.calculate_total()
    
    db.session.commit()
    
    # Get statistics
    total_revenue = db.session.query(db.func.sum(Transaction.total)).scalar() or 0
    today_revenue = db.session.query(db.func.sum(Transaction.total)).filter(
        db.func.date(Transaction.completed_at) == datetime.utcnow().date()
    ).scalar() or 0
    
    occupied_tables = Table.query.filter(Table.status.in_(['occupied', 'bill_ready'])).count()
    
    stats = {
        'total_revenue': round(total_revenue, 2),
        'today_revenue': round(today_revenue, 2),
        'occupied_tables': occupied_tables,
        'total_tables': len(tables)
    }
    
    return render_template('dashboard.html', tables=tables, stats=stats)

# ============= Table Management Routes =============

@app.route('/table/<int:table_id>')
@login_required
def table_detail(table_id):
    table = Table.query.get_or_404(table_id)
    menu_items = MenuItem.query.filter_by(available=True).order_by(MenuItem.category, MenuItem.name).all()
    
    # Get active order
    active_order = table.get_active_order()
    order_items = []
    
    if active_order:
        order_items = OrderItem.query.filter_by(order_id=active_order.id).all()
    
    return render_template('table_detail.html', table=table, menu_items=menu_items, 
                         order_items=order_items, active_order=active_order)

@app.route('/api/table/<int:table_id>/add_item', methods=['POST'])
@login_required
def add_item_to_table(table_id):
    table = Table.query.get_or_404(table_id)
    data = request.json
    
    menu_item_id = data.get('menu_item_id')
    quantity = data.get('quantity', 1)
    
    menu_item = MenuItem.query.get_or_404(menu_item_id)
    
    # Get or create active order
    active_order = table.get_active_order()
    if not active_order:
        active_order = Order(table_id=table.id, status='active')
        db.session.add(active_order)
        db.session.flush()
    
    # Check if item already exists in order
    existing_item = OrderItem.query.filter_by(
        order_id=active_order.id, 
        menu_item_id=menu_item_id
    ).first()
    
    if existing_item:
        existing_item.quantity += quantity
    else:
        order_item = OrderItem(
            order_id=active_order.id,
            menu_item_id=menu_item_id,
            quantity=quantity,
            price=menu_item.price
        )
        db.session.add(order_item)
    
    # Update table status
    table.status = 'occupied'
    table.calculate_total()
    
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': f'{menu_item.name} added to table {table.table_number}',
        'current_total': table.current_total
    })

@app.route('/api/table/<int:table_id>/remove_item/<int:item_id>', methods=['DELETE'])
@login_required
def remove_item_from_table(table_id, item_id):
    table = Table.query.get_or_404(table_id)
    order_item = OrderItem.query.get_or_404(item_id)
    
    db.session.delete(order_item)
    
    # Check if order is now empty
    active_order = table.get_active_order()
    if active_order and len(active_order.items) == 0:
        db.session.delete(active_order)
        table.status = 'available'
    
    table.calculate_total()
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': 'Item removed',
        'current_total': table.current_total
    })

@app.route('/api/table/<int:table_id>/update_quantity/<int:item_id>', methods=['PUT'])
@login_required
def update_item_quantity(table_id, item_id):
    table = Table.query.get_or_404(table_id)
    order_item = OrderItem.query.get_or_404(item_id)
    data = request.json
    
    quantity = data.get('quantity', 1)
    
    if quantity <= 0:
        db.session.delete(order_item)
    else:
        order_item.quantity = quantity
    
    table.calculate_total()
    db.session.commit()
    
    return jsonify({
        'success': True,
        'current_total': table.current_total
    })

@app.route('/api/table/<int:table_id>/complete_bill', methods=['POST'])
@login_required
def complete_bill(table_id):
    table = Table.query.get_or_404(table_id)
    data = request.json
    
    active_order = table.get_active_order()
    if not active_order or len(active_order.items) == 0:
        return jsonify({'success': False, 'message': 'No active order for this table'}), 400
    
    # Calculate totals
    subtotal = active_order.calculate_total()
    tax = subtotal * app.config['TAX_RATE']
    service_charge = subtotal * app.config['SERVICE_CHARGE']
    total = subtotal + tax + service_charge
    
    # Create items JSON
    items_data = []
    for item in active_order.items:
        items_data.append({
            'name': item.menu_item.name,
            'quantity': item.quantity,
            'price': item.price,
            'total': item.get_total()
        })
    
    # Create transaction record
    transaction = Transaction(
        table_number=table.table_number,
        subtotal=subtotal,
        tax=tax,
        service_charge=service_charge,
        total=total,
        payment_method=data.get('payment_method', 'cash'),
        items_json=json.dumps(items_data),
        completed_by=current_user.id
    )
    db.session.add(transaction)
    
    # Delete the order and all its items
    db.session.delete(active_order)
    
    # Reset table to zero
    table.status = 'available'
    table.current_total = 0.0
    
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': f'Payment completed! Table {table.table_number} has been reset.',
        'transaction_id': transaction.id
    })

@app.route('/api/table/<int:table_id>/clear', methods=['POST'])
@login_required
def clear_table(table_id):
    table = Table.query.get_or_404(table_id)
    
    active_order = table.get_active_order()
    if active_order:
        db.session.delete(active_order)
    
    table.status = 'available'
    table.current_total = 0.0
    
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': f'Table {table.table_number} cleared'
    })

# ============= Menu Management Routes =============

@app.route('/menu')
@login_required
def menu():
    search_query = request.args.get('search', '')
    category_filter = request.args.get('category', '')
    
    query = MenuItem.query
    
    if search_query:
        query = query.filter(MenuItem.name.ilike(f'%{search_query}%'))
    
    if category_filter:
        query = query.filter_by(category=category_filter)
    
    menu_items = query.order_by(MenuItem.category, MenuItem.name).all()
    categories = db.session.query(MenuItem.category).distinct().all()
    categories = [c[0] for c in categories if c[0]]
    
    return render_template('menu.html', menu_items=menu_items, categories=categories,
                         search_query=search_query, category_filter=category_filter)

@app.route('/api/menu/add', methods=['POST'])
@login_required
@admin_required
def add_menu_item():
    data = request.json
    
    menu_item = MenuItem(
        name=data.get('name'),
        description=data.get('description'),
        price=float(data.get('price')),
        category=data.get('category'),
        available=True
    )
    
    db.session.add(menu_item)
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': f'{menu_item.name} added to menu',
        'item_id': menu_item.id
    })

@app.route('/api/menu/update/<int:item_id>', methods=['PUT'])
@login_required
@admin_required
def update_menu_item(item_id):
    menu_item = MenuItem.query.get_or_404(item_id)
    data = request.json
    
    menu_item.name = data.get('name', menu_item.name)
    menu_item.description = data.get('description', menu_item.description)
    menu_item.price = float(data.get('price', menu_item.price))
    menu_item.category = data.get('category', menu_item.category)
    menu_item.available = data.get('available', menu_item.available)
    
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': f'{menu_item.name} updated'
    })

@app.route('/api/menu/delete/<int:item_id>', methods=['DELETE'])
@login_required
@admin_required
def delete_menu_item(item_id):
    menu_item = MenuItem.query.get_or_404(item_id)
    
    db.session.delete(menu_item)
    db.session.commit()
    
    return jsonify({
        'success': True,
        'message': f'{menu_item.name} deleted from menu'
    })

# ============= Transaction History Routes =============

@app.route('/transactions')
@login_required
def transactions():
    page = request.args.get('page', 1, type=int)
    per_page = 20
    
    transactions_query = Transaction.query.order_by(Transaction.completed_at.desc())
    transactions_paginated = transactions_query.paginate(page=page, per_page=per_page, error_out=False)
    
    return render_template('transactions.html', transactions=transactions_paginated)

@app.route('/api/transaction/<int:transaction_id>/download_pdf')
@login_required
def download_bill_pdf(transaction_id):
    transaction = Transaction.query.get_or_404(transaction_id)
    
    # Create PDF
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter
    
    # Header
    c.setFont("Helvetica-Bold", 20)
    c.drawString(1 * inch, height - 1 * inch, "Restaurant Management System")
    
    c.setFont("Helvetica", 12)
    c.drawString(1 * inch, height - 1.3 * inch, f"Bill Receipt")
    c.drawString(1 * inch, height - 1.5 * inch, f"Transaction ID: {transaction.id}")
    c.drawString(1 * inch, height - 1.7 * inch, f"Table Number: {transaction.table_number}")
    c.drawString(1 * inch, height - 1.9 * inch, f"Date: {transaction.completed_at.strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Items
    y_position = height - 2.5 * inch
    c.setFont("Helvetica-Bold", 12)
    c.drawString(1 * inch, y_position, "Item")
    c.drawString(3.5 * inch, y_position, "Qty")
    c.drawString(4.5 * inch, y_position, "Price")
    c.drawString(5.5 * inch, y_position, "Total")
    
    y_position -= 0.3 * inch
    c.setFont("Helvetica", 10)
    
    items = json.loads(transaction.items_json)
    for item in items:
        c.drawString(1 * inch, y_position, item['name'][:30])
        c.drawString(3.5 * inch, y_position, str(item['quantity']))
        c.drawString(4.5 * inch, y_position, f"${item['price']:.2f}")
        c.drawString(5.5 * inch, y_position, f"${item['total']:.2f}")
        y_position -= 0.2 * inch
    
    # Totals
    y_position -= 0.3 * inch
    c.line(1 * inch, y_position, 6.5 * inch, y_position)
    y_position -= 0.3 * inch
    
    c.setFont("Helvetica", 11)
    c.drawString(4 * inch, y_position, "Subtotal:")
    c.drawString(5.5 * inch, y_position, f"${transaction.subtotal:.2f}")
    y_position -= 0.2 * inch
    
    c.drawString(4 * inch, y_position, f"Tax ({app.config['TAX_RATE']*100}%):")
    c.drawString(5.5 * inch, y_position, f"${transaction.tax:.2f}")
    y_position -= 0.2 * inch
    
    c.drawString(4 * inch, y_position, f"Service ({app.config['SERVICE_CHARGE']*100}%):")
    c.drawString(5.5 * inch, y_position, f"${transaction.service_charge:.2f}")
    y_position -= 0.2 * inch
    
    c.setFont("Helvetica-Bold", 12)
    c.drawString(4 * inch, y_position, "Total:")
    c.drawString(5.5 * inch, y_position, f"${transaction.total:.2f}")
    
    # Footer
    c.setFont("Helvetica", 10)
    c.drawString(1 * inch, 1 * inch, "Thank you for dining with us!")
    
    c.showPage()
    c.save()
    
    buffer.seek(0)
    return send_file(buffer, as_attachment=True, download_name=f'bill_{transaction.id}.pdf', mimetype='application/pdf')

# ============= Admin Routes =============

@app.route('/admin/users')
@login_required
@admin_required
def admin_users():
    users = User.query.order_by(User.created_at.desc()).all()
    return render_template('admin_users.html', users=users)

@app.route('/api/admin/user/<int:user_id>/update_role', methods=['PUT'])
@login_required
@admin_required
def update_user_role(user_id):
    user = User.query.get_or_404(user_id)
    data = request.json
    
    new_role = data.get('role')
    if new_role in ['admin', 'waiter']:
        user.role = new_role
        db.session.commit()
        return jsonify({'success': True, 'message': f'User role updated to {new_role}'})
    
    return jsonify({'success': False, 'message': 'Invalid role'}), 400

@app.route('/api/admin/user/<int:user_id>/delete', methods=['DELETE'])
@login_required
@admin_required
def delete_user(user_id):
    if user_id == current_user.id:
        return jsonify({'success': False, 'message': 'Cannot delete your own account'}), 400
    
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    
    return jsonify({'success': True, 'message': 'User deleted'})

# ============= Error Handlers =============

@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404

@app.errorhandler(500)
def server_error(e):
    return render_template('500.html'), 500

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
