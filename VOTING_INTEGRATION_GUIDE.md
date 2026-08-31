# 🗳️ Hackathon Voting with Email Verification

Complete email verification system integrated with a voting page for hackathon projects.

## 🎯 What It Does

```
1. User enters email on voting page
   ↓
2. System sends 6-digit verification code to their email
   ↓
3. CODE IS DISPLAYED ON PAGE (you see it immediately!)
   ↓
4. User enters code to verify
   ↓
5. User can now vote for their favorite project
   ↓
6. Vote is submitted ✅
```

---

## 📁 Files Included

| File | Purpose |
|------|---------|
| `app.py` | Python Flask backend server (handles emails & verification) |
| `vote.html` | Hackathon voting page with integrated email verification |
| `index.html` | Standalone verification page (original) |
| `requirements.txt` | Python dependencies |
| `verification.db` | SQLite database (created automatically) |

---

## ⚙️ Setup Instructions

### Step 1: Clone Repository

```bash
git clone https://github.com/Misterhoye10/email-verification-system.git
cd email-verification-system
```

### Step 2: Install Python Dependencies

```bash
pip install -r requirements.txt
```

Or manually:
```bash
pip install Flask==2.3.3
pip install Flask-CORS==4.0.0
```

### Step 3: Get Gmail App Password (CRITICAL!)

1. Go to: **https://myaccount.google.com/security**
2. Enable **2-Step Verification** (if not already enabled)
3. Search for **"App passwords"** or visit: **https://myaccount.google.com/apppasswords**
4. Select:
   - **App:** Mail
   - **Device:** Windows Computer (or your device)
5. Click **Generate**
6. Copy the 16-character password (format: `xxxx xxxx xxxx xxxx`)

### Step 4: Update Email Credentials

Open `app.py` and edit lines 16-17:

```python
SENDER_EMAIL = "your_email@gmail.com"  # Your actual Gmail
APP_PASSWORD = "xxxx xxxx xxxx xxxx"   # Your 16-char app password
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
 * Running on http://127.0.0.1:5000
```

### Step 6: Open the Voting Page

1. Save `vote.html` on your computer
2. **Double-click** the file or **right-click → Open with Browser**
3. You should see the voting page

---

## 🔄 Complete Flow

### 1. **Enter Email**
   - User enters their email address
   - Click "Send Verification Code"

### 2. **See Code Displayed** ✨
   - Code appears on page immediately (e.g., `543210`)
   - Code is also sent to their email
   - Timer shows when code expires (10 minutes)

### 3. **Enter Code**
   - User copies code from page OR checks their email
   - Enters code in the verification field
   - Click "Verify Code"

### 4. **Cast Vote**
   - After verification, voting options appear
   - Select favorite project:
     - Project Alpha - AI Healthcare Solution
     - Project Beta - Climate Data Platform
     - Project Gamma - Education App
     - Project Delta - Financial Assistant
   - Click "Submit Vote"

### 5. **Success!**
   - Vote submitted successfully
   - Can vote again with different email

---

## 🌐 Deploy to Hackathon Server

### For Production (Your Hackathon Domain)

Edit `vote.html` line 285:

**From:**
```javascript
const SERVER_URL = 'http://localhost:5000';
```

**To:**
```javascript
const SERVER_URL = 'https://hack-ai-thon.10alyticsbusiness.ca:5000';
// Or wherever your backend will be hosted
```

The `app.py` is already configured with CORS for:
- `http://localhost:5000`
- `https://hack-ai-thon.10alyticsbusiness.ca`
- `https://hack-ai-thon.10alyticsbusiness.ca/vote`

---

## 🧪 Testing

### Test 1: Send Code
1. Open `vote.html` in browser
2. Enter any email you have access to
3. Click "Send Verification Code"
4. **You should see:**
   - Success message
   - Code displayed on page (e.g., `543210`)
   - Code also sent to your email inbox

### Test 2: Verify Code
1. Copy the code from page (or check your email)
2. Enter it in the code field
3. Click "Verify Code"
4. Voting options should appear

### Test 3: Submit Vote
1. Select any project
2. Click "Submit Vote"
3. Success message appears

---

## 📊 API Endpoints

### 1. Send Code
```
POST /send-code
Content-Type: application/json

Request:
{
  "email": "hoye@gmail.com"
}

Response:
{
  "success": true,
  "message": "Code sent to hoye@gmail.com",
  "code": "543210"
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

Request:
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

Request:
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

## 🐛 Troubleshooting

### ❌ "ModuleNotFoundError: No module named 'flask'"
**Solution:**
```bash
pip install Flask Flask-CORS
```

### ❌ "Error sending email: SMTP authentication failed"
**Solution:**
- Make sure you're using **Gmail App Password** (not regular password)
- Enable **2-Step Verification** in Gmail settings
- Verify `SENDER_EMAIL` and `APP_PASSWORD` in `app.py` are correct

### ❌ "Cannot reach server. Make sure app.py is running"
**Solution:**
- Run `python app.py` in terminal/IDE
- Server should output: `Running on http://127.0.0.1:5000`
- Make sure port 5000 is not in use

### ❌ "Email not received"
**Solution:**
- Check spam/junk folder
- Verify email address exists
- Wait a few seconds (email takes time)
- Check `SENDER_EMAIL` in `app.py` is correct

### ❌ "Code expired before I could verify"
**Solution:**
- Codes expire after 10 minutes
- Click "Resend Code" to get a new one
- To change expiry time, edit `app.py` line 47:
  ```python
  expires_at = datetime.now() + timedelta(minutes=10)  # Change 10 to desired minutes
  ```

### ❌ "CORS Error - Access-Control-Allow-Origin"
**Solution:**
- Make sure `app.py` has your domain in CORS config (lines 14-21)
- Add your domain if missing:
  ```python
  CORS(app, origins=[
      ...your existing domains...,
      "https://yourdomain.com"
  ])
  ```

---

## 🚀 Production Checklist

Before going live:

- [ ] Update `SENDER_EMAIL` and `APP_PASSWORD` in `app.py`
- [ ] Update `SERVER_URL` in `vote.html` to production server
- [ ] Update CORS allowed origins in `app.py` for your domain
- [ ] Remove debug mode: `app.run(debug=False)`
- [ ] Use HTTPS (not HTTP)
- [ ] Set up rate limiting to prevent spam
- [ ] Use environment variables for sensitive data:
  ```python
  import os
  SENDER_EMAIL = os.getenv('SENDER_EMAIL')
  APP_PASSWORD = os.getenv('APP_PASSWORD')
  ```
- [ ] Backup `verification.db` regularly
- [ ] Consider PostgreSQL instead of SQLite for production

---

## 📝 Database Schema

### Table: `codes`
```sql
CREATE TABLE codes (
    id INTEGER PRIMARY KEY,
    email TEXT,
    code TEXT,
    created_at TIMESTAMP,
    expires_at TIMESTAMP,
    verified BOOLEAN DEFAULT 0
)
```

---

## 🔐 Security Notes

⚠️ **Before Production:**
1. **Never commit credentials** - Use environment variables
2. **Use HTTPS** - Always in production
3. **Add rate limiting** - Prevent code brute-force
4. **Validate emails** - Check domain validity
5. **Add CAPTCHA** - Prevent automated voting abuse
6. **Secure database** - Move from SQLite to PostgreSQL
7. **Add authentication** - Track user sessions

---

## 📞 Support

For issues or questions:
1. Check the **Troubleshooting** section above
2. Review server logs in terminal
3. Verify Gmail credentials at `myaccount.google.com/security`
4. Check network connectivity

---

## 📄 License

MIT License - Feel free to use and modify!

---

**Happy Hacking! 🚀🗳️**
