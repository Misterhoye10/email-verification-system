from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import smtplib
from email.message import EmailMessage
import secrets
import sqlite3
from datetime import datetime, timedelta
import os
import sys

if sys.platform == "win32":
    try:
        if sys.stdout and hasattr(sys.stdout, 'reconfigure'):
            sys.stdout.reconfigure(encoding='utf-8')
        if sys.stderr and hasattr(sys.stderr, 'reconfigure'):
            sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

app = Flask(__name__)

# CORS Configuration - Allow requests from all origins for development
CORS(app, resources={r"/*": {"origins": "*"}})

# Gmail Configuration
SENDER_EMAIL = "misttterhoye@gmail.com"
APP_PASSWORD = "cplmoftsmooxfmjd"

# Database setup
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'verification.db')

def init_db():
    """Initialize SQLite database"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS codes (
            id INTEGER PRIMARY KEY,
            email TEXT,
            code TEXT,
            created_at TIMESTAMP,
            expires_at TIMESTAMP,
            verified BOOLEAN DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()
    print("✅ Database initialized")

init_db()

def save_code(email, code):
    """Save verification code to database"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    expires_at = datetime.now() + timedelta(minutes=10)
    cursor.execute(
        'INSERT INTO codes (email, code, created_at, expires_at) VALUES (?, ?, ?, ?)',
        (email, code, datetime.now(), expires_at)
    )
    conn.commit()
    conn.close()
    print(f"📝 Saved code {code} for {email} to database")

def send_email(recipient_email, code):
    """Actually send the code to the email via Gmail SMTP"""
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(SENDER_EMAIL, APP_PASSWORD)
        
        msg = EmailMessage()
        msg['Subject'] = "🔐 Your Verification Code"
        msg['From'] = SENDER_EMAIL
        msg['To'] = recipient_email
        
        html_body = f"""
        <html>
          <body style="font-family: Arial, sans-serif; background: #f5f5f5; padding: 20px;">
            <div style="background: white; padding: 30px; border-radius: 10px; max-width: 400px; margin: 0 auto;">
              <h2 style="color: #333;">Verification Code</h2>
              <p>Enter this code to verify your account:</p>
              <div style="background: #007bff; color: white; padding: 20px; text-align: center; font-size: 32px; letter-spacing: 5px; border-radius: 5px; font-weight: bold;">
                {code}
              </div>
              <p style="color: #999; font-size: 12px; margin-top: 20px;">This code expires in 10 minutes.</p>
              <p style="color: #999; font-size: 12px;">If you didn't request this code, please ignore this email.</p>
            </div>
          </body>
        </html>
        """
        
        msg.set_content(f"Your verification code is: {code}\n\nThis code expires in 10 minutes.")
        msg.add_alternative(html_body, subtype='html')
        
        server.send_message(msg)
        server.quit()
        print(f"📧 Email sent successfully to {recipient_email}")
        return True
    
    except Exception as e:
        print(f"❌ Error sending email: {e}")
        return False

@app.route('/send-code', methods=['POST'])
def send_verification():
    """
    Endpoint: Send verification code to email
    Request: POST /send-code with {"email": "hoye@gmail.com"}
    Response: {"success": true, "message": "Code sent to hoye@gmail.com", "code": "543210"}
    """
    try:
        data = request.json
        email = data.get('email')
        
        if not email:
            return jsonify({'error': 'Email required'}), 400
        
        # Validate email format
        if '@' not in email:
            return jsonify({'error': 'Invalid email format'}), 400
        
        # Generate random 6-digit code
        code = f"{secrets.randbelow(999999):06d}"
        
        # Send email
        if not send_email(email, code):
            return jsonify({'error': 'Failed to send email'}), 500
        
        # Save code to database
        save_code(email, code)
        
        print(f"✅ SUCCESS: Code {code} sent to {email}")
        return jsonify({
            'success': True,
            'message': f'Code sent to {email}',
            'code': code  # For testing/hackathon integration - shows code on UI
        }), 200
    
    except Exception as e:
        print(f"❌ Error in /send-code: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/verify-code', methods=['POST'])
def verify_code():
    """
    Endpoint: Verify the code entered by user
    Request: POST /verify-code with {"email": "hoye@gmail.com", "code": "543210"}
    Response: {"success": true, "message": "Email verified!"}
    """
    try:
        data = request.json
        email = data.get('email')
        provided_code = data.get('code')
        
        if not email or not provided_code:
            return jsonify({'error': 'Email and code required'}), 400
        
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # Get latest code for this email
        cursor.execute(
            'SELECT code, expires_at FROM codes WHERE email = ? AND verified = 0 ORDER BY created_at DESC LIMIT 1',
            (email,)
        )
        result = cursor.fetchone()
        
        if not result:
            conn.close()
            print(f"❌ No code found for {email}")
            return jsonify({'error': 'No code found for this email'}), 404
        
        stored_code, expires_at = result
        
        # Check if expired
        if datetime.fromisoformat(expires_at) < datetime.now():
            conn.close()
            print(f"❌ Code expired for {email}")
            return jsonify({'error': 'Code expired'}), 400
        
        # Check if code matches
        if stored_code != provided_code:
            conn.close()
            print(f"❌ Wrong code for {email}. Expected: {stored_code}, Got: {provided_code}")
            return jsonify({'error': 'Wrong code'}), 400
        
        # Mark as verified
        cursor.execute('UPDATE codes SET verified = 1 WHERE email = ? AND code = ?', 
                      (email, provided_code))
        conn.commit()
        conn.close()
        
        print(f"✅ {email} verified successfully with code {provided_code}!")
        return jsonify({
            'success': True,
            'message': 'Email verified successfully!'
        }), 200
    
    except Exception as e:
        print(f"❌ Error in /verify-code: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/check-status', methods=['POST'])
def check_status():
    """
    Endpoint: Check if email is already verified
    Request: POST /check-status with {"email": "hoye@gmail.com"}
    """
    try:
        data = request.json
        email = data.get('email')
        
        if not email:
            return jsonify({'error': 'Email required'}), 400
        
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT verified FROM codes WHERE email = ? ORDER BY created_at DESC LIMIT 1', (email,))
        result = cursor.fetchone()
        conn.close()
        
        if result:
            verified = result[0]
            return jsonify({
                'verified': bool(verified),
                'email': email
            }), 200
        else:
            return jsonify({
                'verified': False,
                'email': email
            }), 200
    
    except Exception as e:
        print(f"❌ Error in /check-status: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/all-codes', methods=['GET'])
def get_all_codes():
    """
    Endpoint: View all codes in database (FOR TESTING ONLY)
    Request: GET /all-codes
    """
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('SELECT email, code, created_at, verified FROM codes ORDER BY created_at DESC')
        results = cursor.fetchall()
        conn.close()
        
        codes = [
            {
                'email': row[0],
                'code': row[1],
                'created_at': row[2],
                'verified': bool(row[3])
            }
            for row in results
        ]
        
        return jsonify({
            'total': len(codes),
            'codes': codes
        }), 200
    
    except Exception as e:
        print(f"❌ Error in /all-codes: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/', methods=['GET'])
def home():
    """Health check endpoint"""
    return jsonify({
        'status': 'running',
        'message': 'Email Verification Server is running!',
        'endpoints': {
            'send_code': 'POST /send-code',
            'verify_code': 'POST /verify-code',
            'check_status': 'POST /check-status',
            'all_codes': 'GET /all-codes',
            'webhook': 'POST /webhook/incoming-otp'
        }
    }), 200

@app.route('/webhook/incoming-otp', methods=['POST'])
def incoming_otp():
    """
    Endpoint: Inbound Webhook for Cloudflare Email Worker
    Receives parsed OTP code and email, saves to database
    """
    try:
        data = request.json
        if not data:
            return jsonify({'error': 'JSON payload required'}), 400
            
        email = data.get('email', '').strip().lower()
        code = data.get('code', '').strip()
        
        if not email or not code:
            return jsonify({'error': 'Email and code required'}), 400
            
        save_code(email, code)
        print(f"⚡ [CLOUDFLARE INCOMING OTP] Received code {code} for {email}")
        return jsonify({'success': True, 'message': f'Code {code} received for {email}'}), 200
    except Exception as e:
        print(f"❌ Error in /webhook/incoming-otp: {e}")
        return jsonify({'error': str(e)}), 500

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.route('/vote', methods=['GET'])
def serve_vote():
    return send_from_directory(BASE_DIR, 'vote.html')

@app.route('/admin', methods=['GET'])
def serve_admin():
    return send_from_directory(BASE_DIR, 'admin-dashboard.html')

@app.route('/monitor', methods=['GET'])
def serve_monitor():
    return send_from_directory(BASE_DIR, 'bulk-monitor.html')

@app.route('/generator', methods=['GET'])
def serve_generator():
    return send_from_directory(BASE_DIR, 'email-generator.html')

@app.route('/<path:filename>', methods=['GET'])
def serve_static(filename):
    if filename.endswith('.html') or filename.endswith('.js') or filename.endswith('.css') or filename.endswith('.ico') or filename.endswith('.png'):
        return send_from_directory(BASE_DIR, filename)
    return jsonify({'error': 'Not found'}), 404

if __name__ == '__main__':
    print("=" * 50)
    print("🚀 Email Verification Server Starting...")
    print("=" * 50)
    print(f"Sender Email: {SENDER_EMAIL}")
    print(f"Database: verification.db")
    print(f"Server: http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, port=5000)
