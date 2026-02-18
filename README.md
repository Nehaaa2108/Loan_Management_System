# 🏦 Loan Management System

A comprehensive web-based loan management system built with Flask (Python) and MySQL. Supports customer loan applications, employee loan approvals, and payment processing.

---

## ✨ Features

### For Customers:
- 📝 Apply for loans (Personal, Home, Car, Education)
- 📊 View loan status and history
- 💳 Make loan payments
- 📈 Track outstanding balances

### For Employees:
- 🔍 View all loan applications
- ✅ Approve or reject loan applications
- 👥 Manage customer accounts
- 📊 View system statistics and reports

---

## 🚀 Quick Start

### Option 1: Automated Setup (Recommended)
```bash
./setup_mysql.sh
```

### Option 2: Manual Setup
Follow the detailed guide in [MYSQL_SETUP_GUIDE.md](MYSQL_SETUP_GUIDE.md)

---

## 📋 Requirements

- **Python 3.8+**
- **MySQL 8.0+**
- **pip** (Python package manager)

---

## 🎯 Quick Installation

### 1. Install MySQL
```bash
# Ubuntu/Debian
sudo apt install mysql-server

# macOS
brew install mysql
```

### 2. Create Database
```bash
mysql -u root -p
```
```sql
CREATE DATABASE loan_management;
CREATE USER 'loan_admin'@'%' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON loan_management.* TO 'loan_admin'@'%';
FLUSH PRIVILEGES;
EXIT;
```

### 3. Load Schema
```bash
mysql -u loan_admin -p loan_management < Database/database_setup.sql
```

### 4. Configure Database Connection
Edit `backend/db_connection.py`:
```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'loan_admin',
    'password': 'your_password',  # Update this
    'database': 'loan_management',
    'port': 3306
}
```

### 5. Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 6. Run Application
```bash
python app.py
```

### 7. Access Application
- **Local:** http://localhost:5000
- **Remote:** http://YOUR_IP_ADDRESS:5000

---

## 🔐 Default Login Credentials

### Customer Account
- **Email:** customer@gmail.com
- **Password:** password123

### Employee Account
- **Email:** employee@gmail.com
- **Password:** password123

---

## 🌐 Remote Access

The application is configured to accept connections from any IP address on your network.

### Enable Remote Access:

1. **Find your server's IP:**
   ```bash
   hostname -I
   ```

2. **Allow port 5000 in firewall:**
   ```bash
   sudo ufw allow 5000/tcp
   ```

3. **Access from another device:**
   ```
   http://YOUR_SERVER_IP:5000
   ```

---

## 📁 Project Structure

```
Loan_Management_system/
├── backend/
│   ├── app.py                 # Flask application entry point
│   ├── db_connection.py       # MySQL database connection
│   ├── requirements.txt       # Python dependencies
│   ├── routes/
│   │   ├── auth.py           # Authentication routes
│   │   ├── customer.py       # Customer operations
│   │   └── employee.py       # Employee operations
│   └── static/
│       ├── index.html        # Login page
│       ├── customer_dashboard.html
│       ├── employee_dashboard.html
│       ├── apply_loan.html
│       ├── payment.html
│       ├── main.js           # Frontend JavaScript
│       └── style.css         # Styling
├── Database/
│   └── database_setup.sql    # MySQL schema and sample data
├── MYSQL_SETUP_GUIDE.md      # Detailed setup instructions
├── MIGRATION_SUMMARY.md      # Oracle to MySQL migration details
├── setup_mysql.sh            # Automated setup script
└── README.md                 # This file
```

---

## 🛠️ Tech Stack

- **Backend:** Python 3, Flask
- **Database:** MySQL 8.0
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **API:** RESTful API with JSON responses

---

## 📚 Documentation

- **[MYSQL_SETUP_GUIDE.md](MYSQL_SETUP_GUIDE.md)** - Complete setup and configuration guide
- **[MIGRATION_SUMMARY.md](MIGRATION_SUMMARY.md)** - Oracle to MySQL migration details
- **[BUGFIX_FEB11.md](BUGFIX_FEB11.md)** - Recent bug fixes and solutions
- **[DEBUG_REPORT.md](DEBUG_REPORT.md)** - Detailed debug information

---

## 🔧 Troubleshooting

### Connection Refused
- Check if Flask app is running
- Verify firewall allows port 5000
- Ensure both devices are on same network

### Database Connection Error
```bash
# Check MySQL status
sudo systemctl status mysql

# Start MySQL
sudo systemctl start mysql
```

### Access Denied
- Verify credentials in `backend/db_connection.py`
- Ensure user has proper privileges

### Module Not Found
```bash
cd backend
pip install -r requirements.txt
```

---

## 🔐 Security Notes

⚠️ **Important for Production:**

1. **Change default passwords** in database and application
2. **Hash passwords** - Currently stored as plain text!
3. **Use environment variables** for sensitive config
4. **Enable HTTPS** with SSL certificates
5. **Disable debug mode** in production
6. **Use production server** (Gunicorn/uWSGI) instead of Flask dev server

---

## 🧪 Testing

### Test Database Connection:
```bash
cd backend
python db_connection.py
```
Expected output: `Database connection successful!`

### Test Application:
1. Login as customer (customer@gmail.com / password123)
2. Apply for a new loan
3. Login as employee (employee@gmail.com / password123)
4. Approve the loan
5. Login as customer again
6. Make a payment

---

## 📊 Sample Data Included

The database setup includes:
- 3 sample customers
- 2 sample employees
- 3 sample accounts
- 4 sample loans (various statuses)
- 3 sample loan payments

---

## 🤝 API Endpoints

### Authentication
- `POST /api/auth/login` - User login

### Customer Operations
- `GET /api/customer/get-loans/<customer_id>` - Get customer loans
- `POST /api/customer/apply-loan` - Apply for loan
- `POST /api/customer/make-payment` - Make loan payment

### Employee Operations
- `GET /api/employee/get-all-loans` - View all loans
- `POST /api/employee/approve-loan` - Approve loan
- `POST /api/employee/reject-loan` - Reject loan
- `GET /api/employee/get-statistics` - Get dashboard stats

---

## 📝 Recent Changes (Feb 11, 2026)

✅ **Complete migration from Oracle to MySQL**
- Converted all database schemas
- Updated all SQL queries
- Changed connection module
- Fixed all known bugs

✅ **Bug Fixes**
- Employee login issue resolved
- Loan count display corrected
- Status comparison issues fixed

✅ **Remote Access**
- Application configured for network access
- Documentation updated with remote access guide

---

## 📞 Support

For issues or questions:
1. Check [MYSQL_SETUP_GUIDE.md](MYSQL_SETUP_GUIDE.md) troubleshooting section
2. Review application logs in terminal
3. Check MySQL logs: `sudo tail -f /var/log/mysql/error.log`

---

## 📄 License

This project is for educational purposes.

---

## 🎉 Getting Started Now

1. Clone/download this repository
2. Run `./setup_mysql.sh` for automated setup
3. Or follow [MYSQL_SETUP_GUIDE.md](MYSQL_SETUP_GUIDE.md) for manual setup
4. Start the application: `cd backend && python app.py`
5. Open browser: http://localhost:5000

**That's it! Your loan management system is ready to use! 🚀**
