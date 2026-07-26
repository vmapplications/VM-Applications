# VM Applications - University Application Management System

![VM Applications Logo](static/logo.png)

A comprehensive Flask-based application management system for South African university applications. This platform streamlines the entire application process with APS score calculation, document management, and secure payment processing.

## Features

✅ **APS Score Calculator** - Calculate APS scores excluding Life Orientation
✅ **13 South African Universities** - Pre-configured with all public universities
✅ **Multi-Step Application Process** - Personal details, documents, university selection, and payment
✅ **Document Management** - Upload and manage certified documents
✅ **Direct Deposit Payment** - Secure payment processing with verification
✅ **Admin Panel** - Complete management dashboard for applications and payments
✅ **Bank Settings** - Configure bank details for student deposits
✅ **WhatsApp Integration** - Direct contact links in footer
✅ **Email Notifications** - Gmail SMTP for account recovery
✅ **Responsive Design** - Green and gold theme matching company branding

## Technology Stack

- **Backend:** Flask 3.0.3
- **Database:** SQLAlchemy with SQLite (production-ready)
- **Authentication:** Flask-Login with secure password hashing
- **Email:** Flask-Mail with Gmail SMTP
- **Frontend:** Bootstrap 5.3 with custom styling
- **Payment:** Direct bank deposit with proof verification

## System Requirements

- Python 3.8+
- pip (Python package manager)
- Gmail account with App Password
- 50MB available space for document uploads

## Installation & Setup

### Step 1: Clone Repository

```bash
git clone https://github.com/vmapplications/vm-applications.git
cd vm-applications
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Copy `.env.example` to `.env` and fill in your details:

```bash
cp .env.example .env
```

Edit `.env` with your settings:

```env
SECRET_KEY=vm-applications-super-secret-key-change-this-2026
DATABASE_URL=sqlite:///vm_applications.db
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=vmapplicationss@gmail.com
MAIL_PASSWORD=#Vuyani0518
MAIL_DEFAULT_SENDER=no-reply@vmapplications.co.za
ADMIN_EMAIL=vuyani_m@outlook.com
ADMIN_PASSWORD=#Vuyani0518
APPLICATION_FEE=150
```

### Step 5: Initialize Database

```bash
python app.py
```

The database will be created automatically with an admin account.

## Running the Application

### Development Mode

```bash
python app.py
```

Access at `http://localhost:5000`

### Production Deployment

Using Gunicorn (recommended):

```bash
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

## Admin Credentials

- **Email:** vuyani_m@outlook.com
- **Password:** #Vuyani0518

> ⚠️ **Change these credentials immediately after first login!**

## Default Users

Admin account is created automatically on first run with credentials from `.env` file.

## Gmail SMTP Configuration

### Enable Gmail App Password

1. Go to [myaccount.google.com/security](https://myaccount.google.com/security)
2. Enable 2-Step Verification
3. Go to App Passwords and generate a password
4. Use the 16-character password in `.env` as `MAIL_PASSWORD`

**Current Credentials:**
- Email: vmapplicationss@gmail.com
- App Password: #Vuyani0518

## Application Flow

### For Students

1. **Register/Login** - Create account with email and password
2. **Calculate APS** - Use APS calculator to check qualifying universities
3. **New Application**
   - **Step 1:** Enter personal details (name, surname, ID, phone, address, guardian info)
   - **Step 2:** Upload documents (Matric/NSC, ID Copy, Guardian ID, Proof of Address)
   - **Step 3:** Select up to 3 universities and 2 courses per university
   - **Step 4:** Make direct deposit payment of R150 (requires bank reference)
4. **Dashboard** - Track application status and payment verification

### For Admin

1. **Login** - Access admin panel
2. **Bank Settings** - Configure bank account details for student deposits
3. **Applications Tab** - View and manage all submitted applications
4. **Payments Tab** - Verify payment proofs from students
5. **Students Tab** - Monitor student accounts and application progress

## Universities Included

1. University of Cape Town (UCT) - Min APS: 35
2. University of the Witwatersrand (Wits) - Min APS: 34
3. University of Pretoria (UP) - Min APS: 32
4. University of Johannesburg (UJ) - Min APS: 28
5. University of KwaZulu-Natal (UKZN) - Min APS: 28
6. University of the Western Cape (UWC) - Min APS: 24
7. Stellenbosch University - Min APS: 36
8. Rhodes University - Min APS: 32
9. University of Zululand - Min APS: 20
10. University of Venda - Min APS: 18
11. University of Fort Hare - Min APS: 20
12. Cape Peninsula University of Technology (CPUT) - Min APS: 16
13. Durban University of Technology (DUT) - Min APS: 16

## Document Requirements

### Must be Certified
- Matric Certificate or NSC Statement
- ID Copy
- Guardian ID Copy

### Not Required to be Certified
- Proof of Address (utility bill, lease agreement, etc.)

**Accepted formats:** PDF, JPG, JPEG, PNG, DOC, DOCX (Max 50MB)

## Payment Information

### Payment Method: Direct Bank Deposit Only

**Application Fee:** R150 per application

**Payment Process:**
1. Student selects Direct Deposit at payment step
2. Bank details configured by admin are displayed
3. Student transfers R150 to provided bank account
4. Student enters bank reference/transaction ID
5. Admin receives proof of payment notification
6. Admin verifies payment in admin panel
7. Application is marked as verified and submitted

## Contact Information

**Administrator:** Vuyani Mabanga

- **Email:** vmapplicationss@gmail.com
- **WhatsApp:** +27 77 488 7636
- **Phone:** +27 68 305 3577

## APS Score Calculation

Percentage ranges:
- 80-100% = 7 points
- 70-79% = 6 points
- 60-69% = 5 points
- 50-59% = 4 points
- 40-49% = 3 points
- Below 40% = 0 points

**Note:** Life Orientation is automatically excluded from APS calculation.

## Folder Structure

```
vm_applications/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env.example          # Environment configuration template
├── .env                  # Environment configuration (create from example)
├── vm_applications.db    # SQLite database (auto-created)
├── uploads/              # User document uploads
├── static/
│   └── logo.png         # Company logo
└── templates/
    ├── base.html        # Base template with navbar/footer
    ├── index.html       # Home page
    ├── register.html    # Registration page
    ├── login.html       # Login page
    ├── forgot.html      # Password recovery
    ├── reset_password.html  # Password reset
    ├── dashboard.html   # Student dashboard
    ├── calculator.html  # APS calculator
    ├── apply.html       # Multi-step application form
    ├── admin.html       # Admin dashboard
    └── bank_details.html # Bank settings
```

## Security Considerations

✅ **Password Security**
- Minimum 8 characters required
- Hashed with Werkzeug security
- Password reset via email token (24-hour expiry)

✅ **File Upload Security**
- File size limit: 50MB
- Allowed formats: PDF, JPG, JPEG, PNG, DOC, DOCX
- Secure filename handling

✅ **Session Management**
- Secure session cookies
- Login required for sensitive operations
- Admin role verification

✅ **Database Security**
- SQLAlchemy with parameterized queries
- Foreign key constraints
- Data validation and sanitization

## Troubleshooting

### Email Not Sending
- Verify Gmail credentials in `.env`
- Ensure 2-step verification is enabled on Gmail account
- Check that App Password is used (not regular password)
- Verify MAIL_SERVER and MAIL_PORT settings

### Database Errors
- Delete `vm_applications.db` to reset database
- Re-run `python app.py` to recreate
- Ensure folder has write permissions

### File Upload Issues
- Check `uploads/` folder exists and has write permissions
- Verify file size is under 50MB
- Ensure file format is supported

### Admin Login Issues
- Verify admin credentials in `.env`
- Check user record exists in database
- Try password reset if forgotten

## Deployment Notes

### For Production

1. **Change SECRET_KEY** - Generate a new secure key
2. **Update DATABASE_URL** - Use PostgreSQL instead of SQLite
3. **Enable HTTPS** - Use SSL certificates
4. **Set DEBUG=False** - Disable debug mode
5. **Use Environment Variables** - Store sensitive data securely
6. **Add CORS** - If using separate frontend
7. **Configure Logging** - Monitor application errors

### Recommended Hosting

- **Heroku** - Easy deployment with free tier
- **AWS** - EC2 with RDS database
- **DigitalOcean** - Droplets with App Platform
- **PythonAnywhere** - Python-specific hosting

## API Endpoints

```
GET  /                    - Home page
GET  /register            - Registration form
POST /register            - Register new user
GET  /login               - Login form
POST /login               - Authenticate user
GET  /forgot              - Password recovery form
POST /forgot              - Send reset email
GET  /reset_password/<token> - Password reset form
POST /reset_password/<token> - Reset password
GET  /dashboard           - Student dashboard
GET  /calculator          - APS calculator
POST /api/calculate-aps   - Calculate APS score
GET  /application/new     - New application form
POST /application/new     - Submit application
GET  /admin               - Admin dashboard
POST /admin/verify-payment/<app_id> - Verify payment
GET  /admin/bank-details  - Bank settings
POST /admin/bank-details  - Update bank details
GET  /api/universities    - Get universities JSON
GET  /logout              - Logout user
```

## Support

For technical support, contact:
- **Email:** vmapplicationss@gmail.com
- **WhatsApp:** +27 77 488 7636
- **Phone:** +27 68 305 3577

## License

Copyright © 2026 VM Applications. All rights reserved.

## Changelog

### Version 1.0.0 (2026-07-26)
- Initial release
- Multi-step application form
- 13 South African universities
- Direct bank deposit payment
- Admin panel with payment verification
- APS calculator (excluding Life Orientation)
- Document management system
- Email notifications via Gmail SMTP
- WhatsApp integration in footer
- Responsive design with green and gold theme

---

**Last Updated:** 2026-07-26
**Developed for:** VM Applications
**Contact:** vuyani_m@outlook.com
