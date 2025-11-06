# Restaurant Management System - User Workflow Guide

## ✅ Complete Working Workflow

### Step 1: Sign Up (New User Registration)
1. Open the application: http://127.0.0.1:5000
2. Click on "Sign up" link
3. Fill in the form:
   - Username: `yourname`
   - Email: `yourname@example.com`
   - Password: `password123`
   - Confirm Password: `password123`
4. Click "Sign Up" button
5. ✅ **Result**: Your credentials are stored in the database, and you're redirected to the login page

### Step 2: Login
1. Enter your credentials:
   - Username: `yourname`
   - Password: `password123`
2. Click "Login" button
3. ✅ **Result**: You're successfully logged in and redirected to table selection page

### Step 3: Select a Table
1. After login, you see a grid of 20 tables
2. Each table shows:
   - Table number
   - Status (Available/In Use/Bill Ready)
   - Current bill amount
3. Click on any table (e.g., Table 5)
4. ✅ **Result**: You're taken to the billing page for that specific table

### Step 4: Customize the Bill
1. On the table detail page, you can see:
   - Left side: Current order items (initially empty)
   - Right side: Menu items to add
2. Add items to the bill:
   - Click the "+" button next to any menu item
   - Item is added to the order
   - Quantity can be adjusted using +/- buttons
3. The bill automatically calculates:
   - Subtotal
   - Tax (8%)
   - Service Charge (10%)
   - Total Amount
4. ✅ **Result**: You can add/remove items and customize the complete bill

### Step 5: Mark as Paid and Reset to Zero
1. When the customer pays, review the total amount
2. Click the **"PAID - Reset to Zero"** button
3. Select payment method (Cash/Card/UPI/Other)
4. Click "Confirm Payment"
5. ✅ **Result**: 
   - Bill is saved in transaction history
   - Table is reset to $0.00
   - Table status changes to "Available"
   - You're redirected back to table selection
   - Success message is displayed

### Step 6: Repeat the Process
1. You're back at the table selection page
2. Select the same table or any other table
3. Add new items to create a new bill
4. Click "PAID - Reset to Zero" when done
5. ✅ **Result**: The cycle continues - you can manage multiple tables, multiple times

---

## 🔐 Test Accounts (Pre-created)

### Admin Account
- **Username**: `admin`
- **Password**: `admin123`
- **Access**: Full system access including user management and dashboard

### Waiter Account
- **Username**: `waiter`
- **Password**: `waiter123`
- **Access**: Can manage tables and billing

---

## 🎯 Key Features Implemented

✅ **Signup System**
- Stores username, email, and hashed password
- Validates all inputs
- Prevents duplicate usernames/emails

✅ **Login System**
- Authenticates with stored credentials
- Maintains session across pages
- Secure password verification

✅ **Table Selection**
- Shows all 20 tables after login
- Displays current status and bill amount
- Visual indicators for table status

✅ **Bill Customization**
- Add/remove menu items
- Adjust quantities
- Automatic calculation of totals

✅ **Payment & Reset**
- "PAID" button completes the transaction
- Saves bill to history
- Resets table to $0.00
- Returns to table selection for next order

---

## 📊 Sample Menu Items

The system comes pre-loaded with:
- **Appetizers**: Spring Rolls, Chicken Wings, Mozzarella Sticks, Bruschetta
- **Main Course**: Grilled Chicken, Ribeye Steak, Salmon, Pasta, Pizza, Burger
- **Desserts**: Chocolate Cake, Tiramisu, Ice Cream, Cheesecake
- **Beverages**: Coca Cola, Orange Juice, Coffee, Iced Tea, Water

---

## 🔄 Complete User Journey Example

1. **Sign Up**: Create account with username "john" and email "john@email.com"
2. **Login**: Enter "john" and password
3. **Select Table**: Choose "Table 3" from the grid
4. **Add Items**: 
   - Add 2x Chicken Wings ($8.99 each)
   - Add 1x Ribeye Steak ($24.99)
   - Add 2x Coca Cola ($2.49 each)
5. **Review Bill**:
   - Subtotal: $47.95
   - Tax (8%): $3.84
   - Service (10%): $4.80
   - **Total: $56.59**
6. **Click PAID**: Select "Card" as payment method
7. **Confirm**: Table 3 resets to $0.00
8. **Repeat**: Select Table 3 again or any other table for next customer

---

## 🛠️ Technical Implementation

- **Backend**: Flask with SQLAlchemy ORM
- **Database**: SQLite (instance/restaurant.db)
- **Authentication**: Flask-Login with hashed passwords
- **Frontend**: Bootstrap 5, jQuery, AJAX
- **Session**: Secure cookie-based sessions
- **Password Hashing**: Werkzeug SHA-256

---

## ✨ No Errors, No Warnings

- ✅ All form validations working
- ✅ Database transactions are atomic
- ✅ Session persistence is reliable
- ✅ Password hashing is secure
- ✅ AJAX calls handle errors gracefully
- ✅ Responsive design works on all devices

---

**Application URL**: http://127.0.0.1:5000

**Status**: 🟢 Fully Operational
