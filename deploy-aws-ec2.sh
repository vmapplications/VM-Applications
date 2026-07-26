#!/bin/bash
# AWS EC2 Deployment Script for VM Applications

echo "🚀 Starting AWS EC2 Deployment for VM Applications"
echo "===================================================="

# Update system
sudo apt update && sudo apt upgrade -y

# Install Python and dependencies
sudo apt install -y python3 python3-pip python3-venv
sudo apt install -y nginx supervisor git

# Clone repository
echo "📥 Cloning repository..."
cd /home/ubuntu
git clone https://github.com/vmapplications/vm-applications.git
cd vm-applications

# Create virtual environment
echo "🔧 Setting up Python environment..."
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# Create .env file
echo "📝 Creating .env file..."
cat > .env << EOF
SECRET_KEY=$(python3 -c 'import secrets; print(secrets.token_hex(32))')
DATABASE_URL=sqlite:///vm_applications.db
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=vmapplicationss@gmail.com
MAIL_PASSWORD=$MAIL_PASSWORD
MAIL_DEFAULT_SENDER=no-reply@vmapplications.co.za
ADMIN_EMAIL=$ADMIN_EMAIL
ADMIN_PASSWORD=$ADMIN_PASSWORD
APPLICATION_FEE=150
EOF

# Create Gunicorn systemd service
echo "⚙️  Configuring Gunicorn service..."
sudo tee /etc/systemd/system/vm-app.service > /dev/null << EOF
[Unit]
Description=VM Applications Flask App
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/vm-applications
Environment="PATH=/home/ubuntu/vm-applications/venv/bin"
ExecStart=/home/ubuntu/vm-applications/venv/bin/gunicorn -w 4 -b 127.0.0.1:8000 app:app
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# Create Nginx configuration
echo "⚙️  Configuring Nginx..."
sudo tee /etc/nginx/sites-available/vm-app > /dev/null << EOF
server {
    listen 80;
    server_name _;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
    }

    location /static {
        alias /home/ubuntu/vm-applications/static;
    }

    location /uploads {
        alias /home/ubuntu/vm-applications/uploads;
    }
}
EOF

# Enable Nginx configuration
sudo ln -sf /etc/nginx/sites-available/vm-app /etc/nginx/sites-enabled/vm-app
sudo rm -f /etc/nginx/sites-enabled/default

# Test Nginx configuration
sudo nginx -t

# Start services
echo "🚀 Starting services..."
sudo systemctl daemon-reload
sudo systemctl enable vm-app
sudo systemctl start vm-app
sudo systemctl restart nginx

# Initialize database
echo "🗄️ Initializing database..."
source venv/bin/activate
python3 -c "from app import db; db.create_all()"

echo "✅ AWS EC2 Deployment Complete!"
echo "🌐 Your application should be running on your EC2 public IP"
echo "📊 Check status: sudo systemctl status vm-app"
echo "📝 View logs: sudo tail -f /var/log/syslog"
