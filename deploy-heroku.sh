#!/bin/bash
# Heroku Deployment Script for VM Applications

echo "🚀 Starting Heroku Deployment for VM Applications"
echo "================================================="

# Check if Heroku CLI is installed
if ! command -v heroku &> /dev/null; then
    echo "❌ Heroku CLI is not installed"
    echo "Install from: https://devcenter.heroku.com/articles/heroku-cli"
    exit 1
fi

# Get app name from user
read -p "Enter your Heroku app name: " APP_NAME

if [ -z "$APP_NAME" ]; then
    echo "❌ App name cannot be empty"
    exit 1
fi

echo "📝 Logging in to Heroku..."
heroku login

echo "🔧 Creating Heroku app: $APP_NAME"
heroku create $APP_NAME || echo "App already exists"

echo "📋 Setting environment variables..."
read -s -p "Enter SECRET_KEY: " SECRET_KEY
echo
read -s -p "Enter MAIL_PASSWORD (Gmail App Password): " MAIL_PASSWORD
echo
read -p "Enter ADMIN_EMAIL: " ADMIN_EMAIL
read -s -p "Enter ADMIN_PASSWORD: " ADMIN_PASSWORD
echo

heroku config:set \
  SECRET_KEY="$SECRET_KEY" \
  MAIL_PASSWORD="$MAIL_PASSWORD" \
  ADMIN_EMAIL="$ADMIN_EMAIL" \
  ADMIN_PASSWORD="$ADMIN_PASSWORD" \
  -a $APP_NAME

echo "📤 Deploying to Heroku..."
git push heroku main

echo "🗄️ Creating database..."
heroku run python -c "from app import db; db.create_all()" -a $APP_NAME

echo "✅ Deployment complete!"
echo "🌐 Your app is live at: https://$APP_NAME.herokuapp.com"
echo "🔑 Admin credentials from .env"
