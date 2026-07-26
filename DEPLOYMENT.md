# VM Applications - Deployment Guide

## Overview

This guide covers deploying VM Applications to various hosting platforms.

## Option 1: Heroku Deployment (Easiest)

### Prerequisites
- Heroku account (free tier available)
- Heroku CLI installed
- Git configured

### Step 1: Install Heroku CLI

```bash
# macOS
brew tap heroku/brew && brew install heroku

# Ubuntu/Debian
curl https://cli-assets.heroku.com/install-ubuntu.sh | sh

# Windows
choco install heroku-cli
```

### Step 2: Prepare for Deployment

```bash
# Clone repository
git clone https://github.com/vmapplications/vm-applications.git
cd vm-applications

# Ensure you're on main branch
git checkout main
```

### Step 3: Run Deployment Script

```bash
# Make script executable
chmod +x deploy-heroku.sh

# Run deployment
./deploy-heroku.sh
```

The script will:
1. Authenticate with Heroku
2. Create a new app
3. Set environment variables
4. Deploy your code
5. Initialize the database

### Step 4: Configure Custom Domain (Optional)

```bash
heroku domains:add yourdomain.com -a your-app-name
heroku certs:auto:enable -a your-app-name
```

### Step 5: View Logs

```bash
heroku logs -a your-app-name --tail
```

---

## Option 2: AWS EC2 Deployment

### Prerequisites
- AWS Account
- EC2 instance (Ubuntu 20.04 or 22.04 recommended)
- SSH access to instance
- Domain name (optional)

### Step 1: Connect to EC2 Instance

```bash
chmod 400 your-key.pem
ssh -i your-key.pem ubuntu@your-ec2-ip
```

### Step 2: Download and Run Deployment Script

```bash
# Download the deployment script
wget https://raw.githubusercontent.com/vmapplications/vm-applications/main/deploy-aws-ec2.sh

# Make executable
chmod +x deploy-aws-ec2.sh

# Run deployment (requires sudo)
sudo bash deploy-aws-ec2.sh
```

The script will:
1. Update system packages
2. Install Python and dependencies
3. Clone the repository
4. Set up virtual environment
5. Configure Gunicorn
6. Configure Nginx
7. Initialize database
8. Start all services

### Step 3: Configure SSL (HTTPS)

```bash
# Install Certbot
sudo apt install -y certbot python3-certbot-nginx

# Generate certificate
sudo certbot --nginx -d yourdomain.com

# Auto-renewal should be enabled
sudo systemctl enable certbot.timer
```

### Step 4: Set Security Group Rules

In AWS Console:
1. Go to Security Groups
2. Allow:
   - Port 80 (HTTP) from 0.0.0.0/0
   - Port 443 (HTTPS) from 0.0.0.0/0
   - Port 22 (SSH) from your IP only

### Step 5: Monitor Application

```bash
# Check service status
sudo systemctl status vm-app

# View logs
sudo journalctl -u vm-app -f

# Restart service
sudo systemctl restart vm-app
```

---

## Option 3: DigitalOcean App Platform

### Step 1: Connect GitHub Repository

1. Go to DigitalOcean Dashboard
2. Click "Apps" → "Create App"
3. Select GitHub and authorize
4. Choose `vmapplications/vm-applications` repository
5. Select `main` branch

### Step 2: Configure App Spec

```yaml
name: vm-applications
services:
- name: web
  github:
    repo: vmapplications/vm-applications
    branch: main
  build_command: pip install -r requirements.txt
  run_command: gunicorn -w 4 -b 0.0.0.0:8080 app:app
  envs:
  - key: SECRET_KEY
    value: ${SECRET_KEY}
  - key: MAIL_PASSWORD
    value: ${MAIL_PASSWORD}
  - key: ADMIN_EMAIL
    value: ${ADMIN_EMAIL}
  - key: ADMIN_PASSWORD
    value: ${ADMIN_PASSWORD}
```

### Step 3: Set Environment Variables

In DigitalOcean console, add:
- `SECRET_KEY` - Random string
- `MAIL_PASSWORD` - Gmail app password
- `ADMIN_EMAIL` - Admin email
- `ADMIN_PASSWORD` - Admin password

### Step 4: Deploy

Click "Create App" and DigitalOcean will automatically:
1. Build the application
2. Run your app
3. Assign a domain
4. Set up HTTPS

---

## Option 4: PythonAnywhere

### Step 1: Create Account

1. Go to [PythonAnywhere](https://www.pythonanywhere.com)
2. Create free account
3. Verify email

### Step 2: Upload Code

```bash
# Via Git
git clone https://github.com/vmapplications/vm-applications.git
cd vm-applications
```

Or upload files directly via web interface.

### Step 3: Create Virtual Environment

```bash
mkvirtualenv --python=/usr/bin/python3.10 vm-app
pip install -r requirements.txt
```

### Step 4: Configure Web App

1. Go to Web tab
2. Click "Add a new web app"
3. Select "Manual configuration"
4. Choose Python 3.10
5. Set WSGI file path:

```python
# /path/to/vm-applications/wsgi.py
import sys
path = '/home/yourusername/vm-applications'
if path not in sys.path:
    sys.path.append(path)

from app import app as application
```

### Step 5: Configure Virtual Environment Path

Set to: `/home/yourusername/.virtualenvs/vm-app`

### Step 6: Reload Web App

Click "Reload" button

---

## Post-Deployment Checklist

- [ ] Admin credentials changed
- [ ] Gmail SMTP configured and working
- [ ] Database initialized with admin account
- [ ] SSL/HTTPS enabled
- [ ] Static files serving correctly
- [ ] Email notifications tested
- [ ] Bank details configured
- [ ] Upload folder permissions set
- [ ] Backup strategy in place
- [ ] Monitoring/logs configured

---

## Environment Variables Needed

```env
SECRET_KEY=                    # Random secure key
DATABASE_URL=                  # postgresql:// or sqlite://
MAIL_SERVER=smtp.gmail.com     # Gmail SMTP
MAIL_PORT=587                  # SMTP port
MAIL_USERNAME=                 # Gmail email
MAIL_PASSWORD=                 # Gmail app password
MAIL_DEFAULT_SENDER=no-reply@vmapplications.co.za
ADMIN_EMAIL=                   # Admin login email
ADMIN_PASSWORD=                # Admin login password
APPLICATION_FEE=150            # Application fee in Rands
```

---

## Database Configuration

### For Production (PostgreSQL)

```bash
# Heroku - automatic
# AWS - install PostgreSQL
sudo apt install postgresql postgresql-contrib

# DigitalOcean - create managed database
# PythonAnywhere - use MySQL instead
```

Update `.env`:
```env
DATABASE_URL=postgresql://user:password@localhost:5432/vm_applications
```

---

## Troubleshooting

### Application Won't Start

```bash
# Check logs
heroku logs --tail  # Heroku
sudo journalctl -u vm-app -f  # AWS EC2

# Check environment variables
heroku config  # Heroku
env | grep MAIL  # AWS EC2
```

### Database Issues

```bash
# Reinitialize database
heroku run python -c "from app import db; db.drop_all(); db.create_all()"

# Check database connection
heroku pg:info  # For PostgreSQL on Heroku
```

### Email Not Working

1. Verify Gmail app password in `.env`
2. Check 2FA is enabled on Gmail
3. Test SMTP: `telnet smtp.gmail.com 587`
4. Check logs for detailed error

### Static Files Not Loading

```bash
# For Heroku
heroku config:set FLASK_ENV=production

# For AWS EC2, ensure Nginx config points to correct paths
sudo nginx -t  # Test Nginx config
```

---

## Scaling & Performance

### For High Traffic

**Heroku:**
```bash
heroku scale web=2  # Use 2 dynos
```

**AWS EC2:**
- Increase instance size
- Use RDS for database
- Add CloudFront CDN
- Use load balancing

**DigitalOcean:**
- Scale workers
- Use managed database
- Add CDN

---

## Backup Strategy

### Automated Backups

**Heroku:**
```bash
heroku pg:backups:schedule --at '02:00 UTC'  # Daily backups
```

**AWS:**
- Use RDS automated backups
- S3 for file backups

**DigitalOcean:**
- Database backups automatic
- Use Spaces for file backups

### Manual Backup

```bash
# Export database
pg_dump vm_applications > backup.sql

# Backup files
tar -czf uploads-backup.tar.gz uploads/
```

---

## Monitoring

### Recommended Tools

- **Uptime**: StatusPage.io
- **Logs**: Loggly, Datadog
- **Performance**: New Relic
- **Error Tracking**: Sentry
- **Monitoring**: CloudWatch (AWS)

---

## Support & Troubleshooting

For deployment issues:

1. Check application logs
2. Review environment variables
3. Test database connection
4. Verify file permissions
5. Check firewall rules
6. Test email SMTP separately

---

**Deployment Guide Version**: 1.0.0  
**Last Updated**: 2026-07-26  
**For Support**: vmapplicationss@gmail.com
