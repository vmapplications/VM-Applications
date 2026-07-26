from flask import Flask, render_template, request, redirect, url_for, flash, send_from_directory, jsonify
from flask_login import LoginManager, login_user, logout_user, login_required, current_user, UserMixin
from flask_sqlalchemy import SQLAlchemy
from flask_mail import Mail, Message
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from itsdangerous import URLSafeTimedSerializer
import os, json, uuid
from datetime import datetime, timedelta
from dotenv import load_dotenv
from io import BytesIO
import requests

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'vm-applications-super-secret-key-change-this-2026')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///vm_applications.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max file size
app.config['MAIL_SERVER'] = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
app.config['MAIL_PORT'] = int(os.getenv('MAIL_PORT', 587))
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')
app.config['MAIL_DEFAULT_SENDER'] = os.getenv('MAIL_DEFAULT_SENDER')

db = SQLAlchemy(app)
mail = Mail(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'
serializer = URLSafeTimedSerializer(app.config['SECRET_KEY'])

ALLOWED_EXTENSIONS = {'pdf', 'jpg', 'jpeg', 'png', 'doc', 'docx'}
APPLICATION_FEE = int(os.getenv('APPLICATION_FEE', 150))

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# ==================== MODELS ====================
class User(UserMixin, db.Model):
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    full_name = db.Column(db.String(100))
    surname = db.Column(db.String(100))
    title = db.Column(db.String(20))  # Mr, Ms, Mrs, etc
    id_number = db.Column(db.String(20))
    phone = db.Column(db.String(20))
    marital_status = db.Column(db.String(50))
    proof_of_address = db.Column(db.String(255))
    guardian_name = db.Column(db.String(100))
    guardian_phone = db.Column(db.String(20))
    guardian_email = db.Column(db.String(150))
    guardian_id_copy = db.Column(db.String(255))
    is_admin = db.Column(db.Boolean, default=False)
    aps_score = db.Column(db.Integer, default=0)
    subjects = db.Column(db.Text)  # JSON string of subjects with scores
    paid = db.Column(db.Boolean, default=False)
    payment_verified = db.Column(db.Boolean, default=False)
    payment_proof = db.Column(db.String(255))  # Direct deposit proof
    bank_reference = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Document(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(36), db.ForeignKey('user.id'), nullable=False)
    document_type = db.Column(db.String(100), nullable=False)  # Matric Certificate, NSC Statement, ID Copy, Guardian ID Copy, Proof of Address
    file_path = db.Column(db.String(255), nullable=False)
    is_certified = db.Column(db.Boolean, default=False)
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)
    user = db.relationship('User', backref='documents')

class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(36), db.ForeignKey('user.id'), nullable=False)
    university = db.Column(db.String(150), nullable=False)
    course = db.Column(db.String(150), nullable=False)
    application_fee = db.Column(db.Integer, default=APPLICATION_FEE)
    status = db.Column(db.String(50), default='Pending')  # Pending, Submitted, Under Review, Accepted, Rejected
    payment_status = db.Column(db.String(50), default='Not Paid')  # Not Paid, Paid, Verified
    documents_uploaded = db.Column(db.Boolean, default=False)
    personal_details_complete = db.Column(db.Boolean, default=False)
    payment_proof = db.Column(db.String(255))
    bank_reference = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    user = db.relationship('User', backref='applications')

class BankDetails(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    admin_id = db.Column(db.String(36), db.ForeignKey('user.id'), nullable=False)
    bank_name = db.Column(db.String(100), nullable=False)
    account_holder = db.Column(db.String(150), nullable=False)
    account_number = db.Column(db.String(20), nullable=False)
    branch_code = db.Column(db.String(10), nullable=False)
    account_type = db.Column(db.String(50), nullable=False)  # Cheque, Savings, etc
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class PasswordReset(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.String(36), db.ForeignKey('user.id'), nullable=False)
    token = db.Column(db.String(200), unique=True, nullable=False)
    expires_at = db.Column(db.DateTime, nullable=False)
    used = db.Column(db.Boolean, default=False)

# ==================== UNIVERSITIES DATA ====================
UNIVERSITIES_DATA = [
    {
        "name": "University of Cape Town (UCT)",
        "min_aps": 35,
        "application_fee": 150,
        "courses": [
            {"name": "MBChB Medicine", "spaces_available": True},
            {"name": "Engineering", "spaces_available": True},
            {"name": "Law", "spaces_available": True},
            {"name": "Computer Science", "spaces_available": True},
            {"name": "Commerce", "spaces_available": False},
            {"name": "Science", "spaces_available": True}
        ]
    },
    {
        "name": "University of the Witwatersrand (Wits)",
        "min_aps": 34,
        "application_fee": 150,
        "courses": [
            {"name": "Medicine", "spaces_available": True},
            {"name": "Engineering", "spaces_available": True},
            {"name": "Law", "spaces_available": True},
            {"name": "Commerce", "spaces_available": True},
            {"name": "Business Administration", "spaces_available": False},
            {"name": "Education", "spaces_available": True}
        ]
    },
    {
        "name": "University of Pretoria (UP)",
        "min_aps": 32,
        "application_fee": 150,
        "courses": [
            {"name": "Veterinary Science", "spaces_available": True},
            {"name": "Engineering", "spaces_available": True},
            {"name": "Law", "spaces_available": True},
            {"name": "Medicine", "spaces_available": True},
            {"name": "Agriculture", "spaces_available": True},
            {"name": "Economics", "spaces_available": False}
        ]
    },
    {
        "name": "University of Johannesburg (UJ)",
        "min_aps": 28,
        "application_fee": 150,
        "courses": [
            {"name": "Engineering", "spaces_available": True},
            {"name": "Commerce", "spaces_available": True},
            {"name": "Science and Technology", "spaces_available": True},
            {"name": "Information Technology", "spaces_available": True},
            {"name": "Law", "spaces_available": False},
            {"name": "Business", "spaces_available": True}
        ]
    },
    {
        "name": "University of KwaZulu-Natal (UKZN)",
        "min_aps": 28,
        "application_fee": 150,
        "courses": [
            {"name": "Engineering", "spaces_available": True},
            {"name": "Commerce", "spaces_available": True},
            {"name": "Law", "spaces_available": True},
            {"name": "Health Sciences", "spaces_available": True},
            {"name": "Information Technology", "spaces_available": False},
            {"name": "Environmental Sciences", "spaces_available": True}
        ]
    },
    {
        "name": "University of the Western Cape (UWC)",
        "min_aps": 24,
        "application_fee": 150,
        "courses": [
            {"name": "Engineering", "spaces_available": True},
            {"name": "Education", "spaces_available": True},
            {"name": "Community and Health Sciences", "spaces_available": True},
            {"name": "Law", "spaces_available": True},
            {"name": "Arts", "spaces_available": False},
            {"name": "Business", "spaces_available": True}
        ]
    },
    {
        "name": "Stellenbosch University",
        "min_aps": 36,
        "application_fee": 150,
        "courses": [
            {"name": "Engineering", "spaces_available": True},
            {"name": "Medicine", "spaces_available": True},
            {"name": "Law", "spaces_available": True},
            {"name": "Commerce", "spaces_available": True},
            {"name": "Sciences", "spaces_available": False},
            {"name": "Agricultural Sciences", "spaces_available": True}
        ]
    },
    {
        "name": "Rhodes University",
        "min_aps": 32,
        "application_fee": 150,
        "courses": [
            {"name": "Engineering", "spaces_available": True},
            {"name": "Commerce", "spaces_available": True},
            {"name": "Science", "spaces_available": True},
            {"name": "Education", "spaces_available": True},
            {"name": "Law", "spaces_available": False},
            {"name": "Humanities", "spaces_available": True}
        ]
    },
    {
        "name": "University of Zululand",
        "min_aps": 20,
        "application_fee": 150,
        "courses": [
            {"name": "Education", "spaces_available": True},
            {"name": "Commerce", "spaces_available": True},
            {"name": "Science", "spaces_available": True},
            {"name": "Arts", "spaces_available": True},
            {"name": "Engineering", "spaces_available": False},
            {"name": "Law", "spaces_available": True}
        ]
    },
    {
        "name": "University of Venda",
        "min_aps": 18,
        "application_fee": 150,
        "courses": [
            {"name": "Education", "spaces_available": True},
            {"name": "Commerce", "spaces_available": True},
            {"name": "Science", "spaces_available": True},
            {"name": "Engineering", "spaces_available": True},
            {"name": "Humanities", "spaces_available": False},
            {"name": "Computer Science", "spaces_available": True}
        ]
    },
    {
        "name": "University of Fort Hare",
        "min_aps": 20,
        "application_fee": 150,
        "courses": [
            {"name": "Education", "spaces_available": True},
            {"name": "Law", "spaces_available": True},
            {"name": "Commerce", "spaces_available": True},
            {"name": "Science", "spaces_available": True},
            {"name": "Engineering", "spaces_available": False},
            {"name": "Agricultural Sciences", "spaces_available": True}
        ]
    },
    {
        "name": "Cape Peninsula University of Technology (CPUT)",
        "min_aps": 16,
        "application_fee": 150,
        "courses": [
            {"name": "Engineering", "spaces_available": True},
            {"name": "Information Technology", "spaces_available": True},
            {"name": "Business", "spaces_available": True},
            {"name": "Tourism and Hospitality", "spaces_available": True},
            {"name": "Health and Wellness Sciences", "spaces_available": False},
            {"name": "Mechanical Engineering", "spaces_available": True}
        ]
    },
    {
        "name": "Durban University of Technology (DUT)",
        "min_aps": 16,
        "application_fee": 150,
        "courses": [
            {"name": "Engineering", "spaces_available": True},
            {"name": "Information Technology", "spaces_available": True},
            {"name": "Business", "spaces_available": True},
            {"name": "Commerce", "spaces_available": True},
            {"name": "Accounting", "spaces_available": False},
            {"name": "Civil Engineering", "spaces_available": True}
        ]
    }
]

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(user_id)

def send_email(subject, recipients, html_body):
    """Send email to recipients"""
    msg = Message(subject, recipients=recipients)
    msg.html = html_body
    try:
        mail.send(msg)
        return True
    except Exception as e:
        print("Email error:", e)
        return False

def generate_password_reset_token(user_id):
    """Generate a password reset token"""
    token = serializer.dumps(user_id)
    expires = datetime.utcnow() + timedelta(hours=24)
    reset = PasswordReset(user_id=user_id, token=token, expires_at=expires)
    db.session.add(reset)
    db.session.commit()
    return token

def verify_password_reset_token(token):
    """Verify password reset token"""
    try:
        reset = PasswordReset.query.filter_by(token=token, used=False).first()
        if not reset or reset.expires_at < datetime.utcnow():
            return None
        user_id = serializer.loads(token)
        return user_id
    except:
        return None

# ==================== ROUTES ====================

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form.get('email', '').lower().strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        
        if not email or not password:
            flash('Email and password are required', 'danger')
            return redirect(url_for('register'))
        
        if len(password) < 8:
            flash('Password must be at least 8 characters long', 'danger')
            return redirect(url_for('register'))
        
        if password != confirm_password:
            flash('Passwords do not match', 'danger')
            return redirect(url_for('register'))
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered', 'danger')
            return redirect(url_for('register'))
        
        user = User(
            email=email,
            password=generate_password_hash(password)
        )
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email', '').lower().strip()
        password = request.form.get('password', '')
        
        user = User.query.filter_by(email=email).first()
        
        if user and check_password_hash(user.password, password):
            login_user(user)
            next_page = request.args.get('next')
            if next_page:
                return redirect(next_page)
            return redirect(url_for('dashboard'))
        
        flash('Invalid email or password', 'danger')
    
    return render_template('login.html')

@app.route('/forgot', methods=['GET', 'POST'])
def forgot():
    if request.method == 'POST':
        email = request.form.get('email', '').lower().strip()
        user = User.query.filter_by(email=email).first()
        
        if user:
            token = generate_password_reset_token(user.id)
            reset_url = url_for('reset_password', token=token, _external=True)
            html_body = f"""<p>Click the link below to reset your password:</p>
            <a href="{reset_url}">Reset Password</a>"""
            send_email('Password Reset Request', [email], html_body)
            flash('Check your email for password reset instructions', 'info')
        else:
            flash('Email not found', 'warning')
    
    return render_template('forgot.html')

@app.route('/reset_password/<token>', methods=['GET', 'POST'])
def reset_password(token):
    user_id = verify_password_reset_token(token)
    if not user_id:
        flash('Invalid or expired reset link', 'danger')
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        
        if len(password) < 8:
            flash('Password must be at least 8 characters long', 'danger')
            return redirect(url_for('reset_password', token=token))
        
        if password != confirm_password:
            flash('Passwords do not match', 'danger')
            return redirect(url_for('reset_password', token=token))
        
        user = User.query.get(user_id)
        user.password = generate_password_hash(password)
        reset = PasswordReset.query.filter_by(token=token).first()
        reset.used = True
        db.session.commit()
        
        flash('Password reset successfully! Please log in.', 'success')
        return redirect(url_for('login'))
    
    return render_template('reset_password.html', token=token)

@app.route('/dashboard')
@login_required
def dashboard():
    if current_user.is_admin:
        return redirect(url_for('admin_dashboard'))
    
    applications = Application.query.filter_by(user_id=current_user.id).all()
    documents = Document.query.filter_by(user_id=current_user.id).all()
    
    return render_template('dashboard.html', applications=applications, documents=documents)

@app.route('/calculator')
def calculator():
    return render_template('calculator.html')

@app.route('/api/calculate-aps', methods=['POST'])
def calculate_aps():
    data = request.get_json()
    subjects = data.get('subjects', [])
    
    # APS Calculation (excluding Life Orientation)
    total_aps = 0
    for subject in subjects:
        if subject['subject'].lower() != 'life orientation':
            percentage = float(subject['percentage'])
            if percentage >= 80:
                aps = 7
            elif percentage >= 70:
                aps = 6
            elif percentage >= 60:
                aps = 5
            elif percentage >= 50:
                aps = 4
            elif percentage >= 40:
                aps = 3
            else:
                aps = 0
            total_aps += aps
    
    # Filter qualifying universities
    qualifying_universities = []
    for uni in UNIVERSITIES_DATA:
        if total_aps >= uni['min_aps']:
            qualifying_universities.append(uni)
    
    return jsonify({
        'total_aps': total_aps,
        'universities': qualifying_universities
    })

@app.route('/application/new', methods=['GET', 'POST'])
@login_required
def new_application():
    if request.method == 'POST':
        step = request.form.get('step', '1')
        
        if step == '1':  # Personal Details
            current_user.full_name = request.form.get('full_name')
            current_user.surname = request.form.get('surname')
            current_user.title = request.form.get('title')
            current_user.id_number = request.form.get('id_number')
            current_user.phone = request.form.get('phone')
            current_user.marital_status = request.form.get('marital_status')
            current_user.proof_of_address = request.form.get('proof_of_address')
            current_user.guardian_name = request.form.get('guardian_name')
            current_user.guardian_phone = request.form.get('guardian_phone')
            current_user.guardian_email = request.form.get('guardian_email')
            db.session.commit()
            flash('Personal details saved', 'success')
        
        elif step == '2':  # Documents Upload
            # Check if skip for now
            if 'skip_documents' in request.form:
                flash('Documents upload skipped. You can upload them later.', 'info')
            else:
                for doc_type in ['matric_certificate', 'nsc_statement', 'id_copy', 'guardian_id_copy']:
                    if doc_type in request.files:
                        file = request.files[doc_type]
                        if file and file.filename and allowed_file(file.filename):
                            filename = secure_filename(f"{current_user.id}_{doc_type}_{uuid.uuid4().hex}.pdf")
                            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                            os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
                            file.save(filepath)
                            
                            # Check if document already exists
                            existing_doc = Document.query.filter_by(
                                user_id=current_user.id,
                                document_type=doc_type
                            ).first()
                            if existing_doc:
                                existing_doc.file_path = filepath
                                existing_doc.uploaded_at = datetime.utcnow()
                            else:
                                doc = Document(
                                    user_id=current_user.id,
                                    document_type=doc_type,
                                    file_path=filepath,
                                    is_certified=request.form.get(f'{doc_type}_certified') == 'on'
                                )
                                db.session.add(doc)
                db.session.commit()
                flash('Documents uploaded successfully', 'success')
        
        elif step == '3':  # University Selection
            universities = request.form.getlist('universities[]')
            if len(universities) > 3:
                flash('You can select maximum 3 universities', 'warning')
            else:
                for university in universities:
                    courses = request.form.getlist(f'courses_{university}[]')
                    if len(courses) > 2:
                        flash(f'You can select maximum 2 courses per university', 'warning')
                    else:
                        for course in courses:
                            app_obj = Application(
                                user_id=current_user.id,
                                university=university,
                                course=course,
                                application_fee=APPLICATION_FEE
                            )
                            db.session.add(app_obj)
                db.session.commit()
                flash('Universities and courses selected', 'success')
        
        elif step == '4':  # Payment
            payment_method = request.form.get('payment_method')
            applications = Application.query.filter_by(user_id=current_user.id).all()
            
            if payment_method == 'eft':
                if 'payment_proof' in request.files:
                    file = request.files['payment_proof']
                    if file and file.filename and allowed_file(file.filename):
                        filename = secure_filename(f"{current_user.id}_payment_proof_{uuid.uuid4().hex}.pdf")
                        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                        os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
                        file.save(filepath)
                        
                        current_user.payment_proof = filepath
                        current_user.payment_status = 'Pending Verification'
                        current_user.paid = True
                        
                        for app_obj in applications:
                            app_obj.payment_status = 'Pending Verification'
                            app_obj.payment_proof = filepath
                        
                        db.session.commit()
                        flash('Payment proof uploaded. Awaiting admin verification.', 'info')
                else:
                    flash('Please upload payment proof', 'warning')
            
            elif payment_method == 'direct_deposit':
                bank_ref = request.form.get('bank_reference', '')
                current_user.bank_reference = bank_ref
                current_user.payment_status = 'Pending Verification'
                current_user.paid = True
                
                for app_obj in applications:
                    app_obj.payment_status = 'Pending Verification'
                    app_obj.bank_reference = bank_ref
                
                db.session.commit()
                flash('Bank reference received. Awaiting admin verification.', 'info')
    
    universities = UNIVERSITIES_DATA
    applications = Application.query.filter_by(user_id=current_user.id).all()
    documents = Document.query.filter_by(user_id=current_user.id).all()
    
    return render_template('apply.html', universities=universities, applications=applications, documents=documents)

@app.route('/upload/<filename>')
@login_required
def download_upload(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/admin')
@login_required
def admin_dashboard():
    if not current_user.is_admin:
        flash('Access denied', 'danger')
        return redirect(url_for('dashboard'))
    
    applications = Application.query.all()
    users = User.query.filter_by(is_admin=False).all()
    bank_details = BankDetails.query.filter_by(admin_id=current_user.id).first()
    
    return render_template('admin.html', applications=applications, users=users, bank_details=bank_details)

@app.route('/admin/verify-payment/<app_id>', methods=['POST'])
@login_required
def verify_payment(app_id):
    if not current_user.is_admin:
        return jsonify({'success': False, 'message': 'Unauthorized'}), 403
    
    app_obj = Application.query.get(app_id)
    if not app_obj:
        return jsonify({'success': False, 'message': 'Application not found'}), 404
    
    verified = request.form.get('verified') == 'true'
    
    if verified:
        app_obj.payment_status = 'Verified'
        app_obj.status = 'Submitted'
        user = app_obj.user
        user.payment_verified = True
    else:
        app_obj.payment_status = 'Rejected'
    
    db.session.commit()
    return jsonify({'success': True, 'message': 'Payment status updated'})

@app.route('/admin/bank-details', methods=['GET', 'POST'])
@login_required
def bank_details():
    if not current_user.is_admin:
        flash('Access denied', 'danger')
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        bank_name = request.form.get('bank_name')
        account_holder = request.form.get('account_holder')
        account_number = request.form.get('account_number')
        branch_code = request.form.get('branch_code')
        account_type = request.form.get('account_type')
        
        existing = BankDetails.query.filter_by(admin_id=current_user.id).first()
        if existing:
            existing.bank_name = bank_name
            existing.account_holder = account_holder
            existing.account_number = account_number
            existing.branch_code = branch_code
            existing.account_type = account_type
        else:
            bank = BankDetails(
                admin_id=current_user.id,
                bank_name=bank_name,
                account_holder=account_holder,
                account_number=account_number,
                branch_code=branch_code,
                account_type=account_type
            )
            db.session.add(bank)
        
        db.session.commit()
        flash('Bank details saved successfully', 'success')
        return redirect(url_for('admin_dashboard'))
    
    existing = BankDetails.query.filter_by(admin_id=current_user.id).first()
    return render_template('bank_details.html', bank_details=existing)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out', 'info')
    return redirect(url_for('index'))

@app.route('/api/universities')
def get_universities():
    return jsonify(UNIVERSITIES_DATA)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        admin_email = os.getenv('ADMIN_EMAIL', 'vuyani_m@outlook.com')
        admin_password = os.getenv('ADMIN_PASSWORD', '#Vuyani0518')
        if not User.query.filter_by(email=admin_email).first():
            admin = User(
                email=admin_email,
                password=generate_password_hash(admin_password),
                is_admin=True,
                full_name="Admin"
            )
            db.session.add(admin)
            db.session.commit()
    app.run(debug=True)
