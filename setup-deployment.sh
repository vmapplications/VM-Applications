#!/bin/bash
# Automated deployment setup script
# This script helps you choose and configure your deployment method

echo "╔════════════════════════════════════════════════════════════╗"
echo "║   VM Applications - Deployment Setup Wizard                ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

echo "Select deployment platform:"
echo "1) Heroku (Easy, Free tier available)"
echo "2) AWS EC2 (Flexible, Pay-as-you-go)"
echo "3) DigitalOcean (Simple, Affordable)"
echo "4) PythonAnywhere (Easy, Good for beginners)"
echo "5) View Full Documentation"
echo ""
read -p "Enter choice (1-5): " choice

case $choice in
    1)
        echo ""
        echo "🚀 Heroku Deployment Setup"
        echo "==========================="
        echo ""
        echo "Prerequisites:"
        echo "  - Heroku account (free at https://www.heroku.com)"
        echo "  - Heroku CLI installed"
        echo ""
        echo "Steps:"
        echo "  1. chmod +x deploy-heroku.sh"
        echo "  2. ./deploy-heroku.sh"
        echo ""
        echo "The script will guide you through:"
        echo "  - Heroku login"
        echo "  - App creation"
        echo "  - Environment variable configuration"
        echo "  - Database initialization"
        echo ""
        ;;
    2)
        echo ""
        echo "🚀 AWS EC2 Deployment Setup"
        echo "============================"
        echo ""
        echo "Prerequisites:"
        echo "  - AWS Account"
        echo "  - EC2 instance (Ubuntu 20.04 or 22.04)"
        echo "  - SSH access to instance"
        echo ""
        echo "Steps:"
        echo "  1. SSH into your EC2 instance"
        echo "  2. chmod +x deploy-aws-ec2.sh"
        echo "  3. sudo bash deploy-aws-ec2.sh"
        echo ""
        echo "The script will:"
        echo "  - Update system packages"
        echo "  - Install Python and dependencies"
        echo "  - Clone repository"
        echo "  - Configure Gunicorn and Nginx"
        echo "  - Set up SSL with Certbot"
        echo "  - Initialize database"
        echo ""
        ;;
    3)
        echo ""
        echo "🚀 DigitalOcean Deployment Setup"
        echo "================================="
        echo ""
        echo "Steps:"
        echo "  1. Go to https://www.digitalocean.com"
        echo "  2. Sign up or login"
        echo "  3. Go to Apps → Create App"
        echo "  4. Connect GitHub repository"
        echo "  5. Select main branch"
        echo "  6. Set environment variables:"
        echo "     - SECRET_KEY"
        echo "     - MAIL_PASSWORD"
        echo "     - ADMIN_EMAIL"
        echo "     - ADMIN_PASSWORD"
        echo "  7. Click Deploy"
        echo ""
        echo "DigitalOcean will automatically:"
        echo "  - Build your app"
        echo "  - Set up HTTPS"
        echo "  - Provide a domain"
        echo ""
        ;;
    4)
        echo ""
        echo "🚀 PythonAnywhere Deployment Setup"
        echo "==================================="
        echo ""
        echo "Steps:"
        echo "  1. Go to https://www.pythonanywhere.com"
        echo "  2. Sign up free account"
        echo "  3. Go to Consoles → Bash"
        echo "  4. Clone repository"
        echo "  5. Create virtual environment"
        echo "  6. Install requirements"
        echo "  7. Go to Web tab → Add new web app"
        echo "  8. Configure WSGI file"
        echo "  9. Set environment variables"
        echo "  10. Reload and access at pythonanywhere.com URL"
        echo ""
        ;;
    5)
        echo ""
        echo "📖 Opening DEPLOYMENT.md..."
        cat DEPLOYMENT.md | less
        ;;
    *)
        echo "❌ Invalid choice"
        exit 1
        ;;
esac

echo "📚 For more details, see DEPLOYMENT.md"
echo ""
echo "Support: vmapplicationss@gmail.com"
echo ""
