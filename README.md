# 🔐 Email Verification System

A complete email verification system with Python Flask backend and HTML/JavaScript frontend. Send verification codes to real email addresses and verify them in real-time.

## Features

✅ Send verification codes to real emails  
✅ Store codes in SQLite database  
✅ Verify codes with expiration time  
✅ Beautiful responsive UI  
✅ Real-time code verification  
✅ Testing endpoints for debugging  

---

## How It Works

```
1. User enters email (e.g., hoye@gmail.com)
   ↓
2. Python server generates random code
   ↓
3. Code is sent to Gmail via SMTP
   ↓
4. Code arrives in user's real inbox
   ↓
5. User enters code in website form
   ↓
6. Python server verifies code matches
   ↓
7. ✅ Email verified!
```

---

## Setup Instructions

### Step 1: Clone or Download Repository

```bash
git clone https://github.com/Misterhoye10/email-verification-system.git
cd email-verification-system
```

### Step 2: Install Python Dependencies

```bash
pip install -r requirements.txt
```

**If you don't have the requirements.txt, install manually:**
```bash
pip install Flask==2.3.3
pip install Flask-CORS==4.0.0
```

### Step 3: Get Gmail App Password (CRITICAL!)

Gmail doesn't allow regular passwords in apps. Follow these steps:

1. Go to: **https://myaccount.google.com/security**
2. Enable **2-Step Verification** (if not already enabled)
3. Search for **"App passwords"** or go directly to: **https://myaccount.google.com/apppasswords**
4. Select:
   - App: **Mail**
   - Device: **Windows Computer** (or your device)
5. Click **Generate**
6. Copy the 16-character password (format: `xxxx xxxx xxxx xxxx`)

### Step 4: Update Email Credentials in Code

Open `app.py` and edit these lines (around line 14-15):

```python
SENDER_EMAIL = "your_email@gmail.com"  # ← Your actual Gmail
APP_PASSWORD = "xxxx xxxx xxxx xxxx"   # ← Your 16-char app password
```

**Example:**
```python
SENDER_EMAIL = "misterhoye10@gmail.com"
APP_PASSWORD = "abcd efgh ijkl mnop"
```

### Step 5: Run the Server

```bash
python app.py
```

**Expected Output:**
```
==================================================
🚀 Email Verification Server Starting...
==================================================
Sender Email: misterhoye10@gmail.com
Database: verification.db
Server: http://localhost:5000
==================================================
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

### Step 6: Open the Website

1. Save `index.html` on your computer
2. Open it in a web browser (double-click the file or right-click → Open with Browser)
3. You should see the verification form

---

## How to Test

### Complete Flow Test:

1. **Server Running?**
   - Make sure `python app.py` is running in terminal/IDE

2. **Open Website**
   - Open `index.html` in your browser

3. **Enter Email**
   - Enter a real email you have access to (e.g., `hoye@gmail.com`)
   - Click "Send Verification Code"

4. **Check for Success**
   - You should see: `✅ Code sent to hoye@gmail.com`
   - For testing, the code is shown in the info box

5. **Check Your Email**
   - Go to your Gmail inbox
   - Look for email from your sender account
   - Copy the 6-digit code

6. **Enter Code in Website**
   - Paste the code in the form
   - Click "Verify Code"

7. **Success!**
   - You should see: `✅ Email Verified Successfully!`

---

## API Endpoints

### 1. Send Code
```
POST /send-code
Content-Type: application/json

{
  "email": "hoye@gmail.com"
}

Response:
{
  "success": true,
  "message": "Code sent to hoye@gmail.com",
  "code": "543210"  // For testing only
}
```

**Test with curl:**
```bash
curl -X POST http://localhost:5000/send-code \
  -H "Content-Type: application/json" \
  -d '{"email": "hoye@gmail.com"}'
```

### 2. Verify Code
```
POST /verify-code
Content-Type: application/json

{
  "email": "hoye@gmail.com",
  "code": "543210"
}

Response:
{
  "success": true,
  "message": "Email verified successfully!"
}
```

**Test with curl:**
```bash
curl -X POST http://localhost:5000/verify-code \
  -H "Content-Type: application/json" \
  -d '{"email": "hoye@gmail.com", "code": "543210"}'
```

### 3. Check Status
```
POST /check-status
Content-Type: application/json

{
  "email": "hoye@gmail.com"
}

Response:
{
  "verified": true,
  "email": "hoye@gmail.com"
}
```

### 4. View All Codes (Testing Only)
```
GET /all-codes

Response:
{
  "total": 3,
  "codes": [
    {
      "email": "hoye@gmail.com",
      "code": "543210",
      "created_at": "2024-01-15 10:30:45.123456",
      "verified": true
    },
    ...
  ]
}
```

**Test:**
```bash
curl http://localhost:5000/all-codes
```

---

## Directory Structure

```
email-verification-system/
├── app.py              # Flask backend server
├── index.html          # Frontend website
├── requirements.txt    # Python dependencies
├── verification.db    # SQLite database (created automatically)
└── README.md          # This file
```

---

## Troubleshooting

### ❌ "ModuleNotFoundError: No module named 'flask'"
**Solution:** Install Flask
```bash
pip install Flask Flask-CORS
```

### ❌ "Error sending email: SMTP authentication failed"
**Solution:** 
- Make sure you're using Gmail App Password (not your regular password)
- Enable 2-Step Verification in Gmail settings
- Check that `SENDER_EMAIL` and `APP_PASSWORD` are correct in `app.py`

### ❌ "Cannot reach server. Make sure app.py is running on port 5000"
**Solution:**
- Make sure you ran `python app.py`
- Check that Flask server is running (you should see output in terminal)
- Make sure port 5000 is not in use by another program

### ❌ "Email not received"
**Solution:**
- Check spam/junk folder
- Make sure email address exists
- Check that `SENDER_EMAIL` in `app.py` is correct
- Wait a few seconds (email delivery takes time)

### ❌ "Code expired before I could verify"
**Solution:**
- Codes expire after 10 minutes
- You can click "Resend Code" to get a new one
- Change expiry time in `app.py` line 33: `timedelta(minutes=10)`

---

## Production Checklist

Before going live, make these changes:

1. **Remove test code display**
   - In `app.py`, line 135, remove: `'code': code`
   - In `index.html`, line 202, remove the testing info message

2. **Use environment variables**
   ```python
   import os
   SENDER_EMAIL = os.getenv('SENDER_EMAIL')
   APP_PASSWORD = os.getenv('APP_PASSWORD')
   ```

3. **Add rate limiting**
   - Limit requests per IP address
   - Prevent spam/abuse

4. **Use HTTPS**
   - Deploy with SSL certificate
   - Never send credentials over HTTP

5. **Database backup**
   - Regular backups of `verification.db`
   - Move to PostgreSQL for production

---

## License

MIT License - feel free to use this project however you want!

---

**Happy coding! 🚀**