# VM Applications - Quick Start Guide

## 🚀 Quick Installation (5 minutes)

### Prerequisites
- Python 3.8 or higher
- pip (comes with Python)
- Gmail account (for email notifications)

### Step 1: Clone and Setup
```bash
git clone https://github.com/vmapplications/vm-applications.git
cd vm-applications
python -m venv venv
source venv/bin/activate  # macOS/Linux
# OR
venv\Scripts\activate     # Windows
```

### Step 2: Install & Configure
```bash
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your Gmail and admin credentials
```

### Step 3: Run
```bash
python app.py
```

Visit: `http://localhost:5000`

## 📝 First Time Setup

### 1. Configure Bank Details (Admin)
- Login with credentials from `.env`
- Click "Bank Settings"
- Enter your bank account details
- Students will see these during payment

### 2. Test Application Flow
1. Register as a student (new email)
2. Calculate APS score
3. Start new application
4. Complete all steps
5. Verify payment in admin panel

## 🎯 Admin Credentials

**Default Login:**
- Email: `vuyani_m@outlook.com`
- Password: `#Vuyani0518`

⚠️ **Change immediately after first login!**

## 📧 Gmail Setup (5 minutes)

1. Go to [myaccount.google.com/security](https://myaccount.google.com/security)
2. Enable "2-Step Verification"
3. Go to "App Passwords"
4. Generate password for "Mail" on "Windows Computer" (or your device)
5. Copy the 16-character password
6. Paste in `.env` as `MAIL_PASSWORD`

## 💰 Payment Setup

### Configure Bank Account
1. Admin login
2. Click "Bank Settings"
3. Enter:
   - Bank Name (e.g., FNB, ABSA, Nedbank)
   - Account Holder Name
   - Account Number
   - Branch Code
   - Account Type (Cheque/Savings)

### Student Payment Process
1. Complete all application steps
2. On payment step, select "Direct Deposit"
3. Bank details appear automatically
4. Student transfers R150
5. Enter transaction reference
6. Submit application
7. Admin verifies payment
8. Application confirmed

## 📱 WhatsApp Integration

Already configured in footer with admin contact.

**Contact Details:**
- WhatsApp: +27 77 488 7636
- Phone: +27 68 305 3577
- Email: vmapplicationss@gmail.com

## ✅ Testing Checklist

- [ ] Register new student account
- [ ] Login with student credentials
- [ ] Use APS calculator
- [ ] Start new application
- [ ] Fill personal details
- [ ] Skip/upload documents
- [ ] Select universities and courses
- [ ] Enter payment details
- [ ] Admin verifies payment
- [ ] View application status

## 🐛 Common Issues

### "Email not sending"
- Check Gmail App Password in `.env`
- Verify 2-step verification is enabled
- Ensure correct email format

### "Application won't submit"
- Payment must be verified first
- All required fields must be filled
- At least one university must be selected

### "Database errors"
- Delete `vm_applications.db`
- Re-run `python app.py`
- Database will be recreated

## 🚀 Deployment

### Heroku
```bash
heroku create your-app-name
git push heroku main
heroku config:set SECRET_KEY=your-secret-key
heroku run python -c "from app import db; db.create_all()"
```

### Windows/Linux Server
```bash
install-python
cd /path/to/app
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

## 📞 Support

**Admin Contact:**
- Name: Vuyani Mabanga
- Email: vmapplicationss@gmail.com
- WhatsApp: +27 77 488 7636
- Phone: +27 68 305 3577

## 📚 Documentation

See `README.md` for complete documentation.

---

**Ready to start?** Run `python app.py` and visit `http://localhost:5000`
