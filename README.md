# Restaurant Management System (RMS)

A comprehensive web-based Restaurant Management System built with Flask, SQLAlchemy, and Bootstrap.

## Features

### 🔐 User Authentication
- Secure login and signup system
- Password hashing using Werkzeug
- Session-based authentication with Flask-Login
- Role-based access control (Admin/Waiter)

### 🍽️ Table Management
- Manage multiple restaurant tables (20 tables by default)
- Real-time table status tracking (Available, Occupied, Bill Ready)
- Dynamic bill calculation with tax and service charges
- Add/remove items from table orders
- Quantity adjustment for ordered items

### 💰 Billing System
- Automatic bill calculation with:
  - Subtotal
  - Tax (8%)
  - Service charge (10%)
  - Grand total
- Multiple payment methods (Cash, Card, UPI, Other)
- Bill completion and table reset
- Transaction history tracking

### 📊 Admin Dashboard
- Real-time statistics:
  - Today's revenue
  - Total revenue
  - Occupied tables count
  - Total tables
- Visual table status grid
- Auto-refresh capability

### 📋 Menu Management
- Add, edit, and delete menu items (Admin only)
- Categorized menu (Appetizer, Main, Dessert, Beverage)
- Search and filter functionality
- Toggle item availability
- Price management

### 📜 Transaction History
- Complete transaction records
- Detailed bill information
- PDF bill download
- Pagination for easy navigation
- Filter and search capabilities

### 👥 User Management (Admin)
- View all registered users
- Change user roles
- Delete user accounts
- User activity tracking

## Technology Stack

### Backend
- **Flask** - Web framework
- **SQLAlchemy** - ORM for database operations
- **Flask-Login** - User session management
- **Werkzeug** - Password hashing and security
- **ReportLab** - PDF generation

### Frontend
- **Bootstrap 5** - Responsive UI framework
- **Bootstrap Icons** - Icon library
- **jQuery** - AJAX and DOM manipulation
- **HTML/CSS/JavaScript** - Core web technologies

### Database
- **SQLite** - Default database (easily switchable to MySQL/PostgreSQL)

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or download the project**
   ```bash
   cd c:\resturant
   ```

2. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

3. **Initialize the database**
   ```bash
   python init_db.py
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the application**
   - Open your browser and navigate to: `http://localhost:5000`

## Default Login Credentials

### Admin Account
- **Username:** admin
- **Password:** admin123

### Waiter Account
- **Username:** waiter
- **Password:** waiter123

**⚠️ Important:** Change these default passwords in production!

## Project Structure

```
resturant/
├── app.py                 # Main application file
├── models.py              # Database models
├── config.py              # Configuration settings
├── init_db.py             # Database initialization script
├── requirements.txt       # Python dependencies
├── restaurant.db          # SQLite database (created after init)
└── templates/            # HTML templates
    ├── base.html         # Base template
    ├── login.html        # Login page
    ├── signup.html       # Signup page
    ├── dashboard.html    # Main dashboard
    ├── table_detail.html # Table order management
    ├── menu.html         # Menu management
    ├── transactions.html # Transaction history
    ├── admin_users.html  # User management
    ├── 404.html          # 404 error page
    └── 500.html          # 500 error page
```

## Database Schema

### Users
- id, username, email, password_hash, role, created_at

### Tables
- id, table_number, status, current_total

### MenuItem
- id, name, description, price, category, available, created_at

### Order
- id, table_id, status, created_at, updated_at

### OrderItem
- id, order_id, menu_item_id, quantity, price

### Transaction
- id, table_number, subtotal, tax, service_charge, total, payment_method, items_json, completed_by, completed_at

## Usage Guide

### For Waiters

1. **Login** with your credentials
2. **View Dashboard** to see all tables and their status
3. **Select a Table** to manage orders
4. **Add Items** from the menu to the table
5. **Adjust Quantities** as needed
6. **Complete Bill** when customer is ready to pay
7. **View Transaction History** for past orders

### For Admins

All waiter functions PLUS:

1. **Manage Menu Items**
   - Add new items
   - Edit prices and descriptions
   - Toggle availability
   - Delete items

2. **Manage Users**
   - View all users
   - Change user roles
   - Delete user accounts

3. **View Analytics**
   - Today's revenue
   - Total revenue
   - Table occupancy

## API Endpoints

### Authentication
- `POST /login` - User login
- `POST /signup` - User registration
- `GET /logout` - User logout

### Tables
- `GET /dashboard` - View all tables
- `GET /table/<id>` - View table details
- `POST /api/table/<id>/add_item` - Add item to table
- `DELETE /api/table/<id>/remove_item/<item_id>` - Remove item
- `PUT /api/table/<id>/update_quantity/<item_id>` - Update quantity
- `POST /api/table/<id>/complete_bill` - Complete bill
- `POST /api/table/<id>/clear` - Clear table

### Menu
- `GET /menu` - View menu
- `POST /api/menu/add` - Add menu item (Admin)
- `PUT /api/menu/update/<id>` - Update menu item (Admin)
- `DELETE /api/menu/delete/<id>` - Delete menu item (Admin)

### Transactions
- `GET /transactions` - View transaction history
- `GET /api/transaction/<id>/download_pdf` - Download bill PDF

### Admin
- `GET /admin/users` - View all users (Admin)
- `PUT /api/admin/user/<id>/update_role` - Update user role (Admin)
- `DELETE /api/admin/user/<id>/delete` - Delete user (Admin)

## Configuration

Edit `config.py` to customize:

```python
SECRET_KEY = 'your-secret-key'  # Change in production
SQLALCHEMY_DATABASE_URI = 'sqlite:///restaurant.db'  # Or use MySQL/PostgreSQL
NUMBER_OF_TABLES = 20  # Number of restaurant tables
TAX_RATE = 0.08  # 8% tax
SERVICE_CHARGE = 0.10  # 10% service charge
```

## Optional Features Implemented

✅ **PDF Bill Download** - Generate and download bills as PDF
✅ **Role-based Access** - Admin and Waiter roles with different permissions
✅ **Search & Filter Menu** - Search menu items and filter by category
✅ **Real-time Updates** - AJAX for dynamic updates without page reload

## Security Features

- Password hashing with Werkzeug
- Session-based authentication
- CSRF protection (Flask default)
- Role-based access control
- SQL injection prevention (SQLAlchemy ORM)

## Future Enhancements

- Real-time updates using WebSockets
- Kitchen display system
- Inventory management
- Employee shift management
- Customer reservation system
- Multi-language support
- Dark mode
- Mobile app

## Troubleshooting

### Database locked error
- Close any other connections to the database
- Restart the application

### Port already in use
- Change the port in `app.py`: `app.run(debug=True, port=5001)`

### Module not found
- Ensure all packages are installed: `pip install -r requirements.txt`

## License

This project is open-source and available for educational purposes.

## Support

For issues or questions, please check the code comments or create an issue in the project repository.

---

**Built with ❤️ for efficient restaurant management**
