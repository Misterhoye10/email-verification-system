# 🔐 Email Verification System for Hackathon Voting

Complete email verification system with Python Flask backend and HTML frontend. Perfect for hackathon voting with real-time code tracking.

## ✨ What It Does

```
FLOW:
1. User enters email on ANY website
   ↓
2. Your Flask server sends 6-digit code to their email
   ↓
3. You see that code in YOUR Admin Dashboard (in real-time!)
   ↓
4. User enters code on their website to verify
   ↓
5. ✅ Email verified!
```

---

## 📁 Files Overview

| File | Purpose |
|------|---------|
| `app.py` | Python Flask backend (sends emails, stores codes) |
| `admin-dashboard.html` | **YOUR control panel** - See all codes in real-time |
| `vote.html` | Standalone voting page (if you want to host it) |
| `index.html` | Original verification page |
| `requirements.txt` | Python dependencies |
| `verification.db` | SQLite database (auto-created) |

---

## 🚀 Quick Start (5 Minutes)

### Step 1: Clone Repository

```bash
git clone https://github.com/Misterhoye10/email-verification-system.git
cd email-verification-system
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Run Flask Server

```bash
python app.py
```

**You should see:**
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

**⚠️ KEEP THIS TERMINAL OPEN** - Your server must stay running!

### Step 4: Open Admin Dashboard

1. Open `admin-dashboard.html` in your browser
   - Double-click the file
   - Or right-click → Open with → Browser
2. You should see the dashboard with stats (Total: 0, Verified: 0, etc.)

**That's it!** ✅

---

## 🎯 How to Use (With Hackathon Site)

### User's Perspective:
1. User goes to: `https://hack-ai-thon.10alyticsbusiness.ca/vote`
2. User enters their email (e.g., `john@gmail.com`)
3. User clicks "Send Verification Code"
4. Code is sent to their inbox

### Your Perspective:
1. **You're watching your Admin Dashboard**
2. **Code INSTANTLY appears** on your screen!
3. You see:
   - Email: `john@gmail.com`
   - Code: `543210` (displayed in big blue box)
   - Time sent: `2026-08-31 12:45:30`
   - Status: `⏳ Pending`

### Verification Flow:
1. User gets code in their email (or sees it on their website)
2. User enters code on their website
3. Your dashboard updates: Status changes to `✅ Verified`
4. ✅ Email verified!

---

## 🔄 Real-Time Sync Explained

**Q: How does the sync work?**

**A:** Simple! Your Admin Dashboard **polls your server every 2 seconds:**

```javascript
// Dashboard auto-refreshes every 2 seconds
setInterval(() => {
    fetch('http://localhost:5000/all-codes')
    .then(response => response.json())
    .then(data => displayCodes(data.codes))
}, 2000);
```

**Flow:**
```
User enters email on hackathon site
    ↓
Hackathon site calls your server: POST /send-code
    ↓
Your server stores code in database
    ↓
Your Admin Dashboard polls: GET /all-codes
    ↓
Dashboard shows: "john@gmail.com | 543210"
    ↓
You see it on your screen! ✅
```

---

## 🔐 Security & Matching

**Q: How do you know it's the RIGHT email's code?**

**A:** The database stores everything together:

```sql
Table: codes
├─ email: john@gmail.com
├─ code: 543210
├─ created_at: 2026-08-31 12:45:30
├─ verified: false
└─ expires_at: 2026-08-31 12:55:30
```

**When user verifies:**
1. User sends: `email: john@gmail.com, code: 543210`
2. Server checks: Does this code match this email?
3. If YES → Mark as verified ✅
4. If NO → Reject ❌

**Your Dashboard shows:**
```
Email: john@gmail.com
Code: 543210
Status: ⏳ Pending → ✅ Verified
```

So you ALWAYS know which email got which code!

---

## 📊 Admin Dashboard Features

### Stats Section:
```
📊 Total Codes Sent: 5
✅ Verified: 3
⏳ Pending: 2
📧 Unique Emails: 4
```

### Real-Time Table:
| Email | Code | Sent At | Status | Action |
|-------|------|---------|--------|--------|
| john@gmail.com | **543210** | 12:45:30 | ✅ Verified | ✓ Done |
| jane@gmail.com | **987654** | 12:50:15 | ⏳ Pending | ⌛ Waiting |
| admin@gmail.com | **112233** | 12:55:45 | ✅ Verified | ✓ Done |

### Controls:
- 🔄 **Refresh Now** - Manual refresh
- 🗑️ **Clear All** - Reset database
- **Auto-refresh** checkbox - Enable/disable 2-second auto-refresh
- 📋 **Copy** button - Copy code to clipboard

---

## 🌐 Using with Hackathon Website

### WITHOUT Hosting Your Site:

**Your Setup:**
```
Your Computer (Local):
├─ python app.py (running on localhost:5000)
└─ admin-dashboard.html (you viewing this)

Hackathon Server (Remote):
└─ https://hack-ai-thon.10alyticsbusiness.ca/vote
```

**Problem:** Hackathon site can't reach `localhost:5000`

### Solution: Use ngrok (Bridge Local to Internet)

1. **Download ngrok:** https://ngrok.com
2. **Start Flask server:**
   ```bash
   python app.py
   ```
3. **In NEW terminal, run ngrok:**
   ```bash
   ngrok http 5000
   ```
4. **You'll see:**
   ```
   Forwarding: https://abc123def456.ngrok.io → http://localhost:5000
   ```
5. **Share this URL** with hackathon team:
   - Tell them: "Use `https://abc123def456.ngrok.io` as server"
   - They add to their website

**Now:**
✅ Hackathon site sends emails to your server  
✅ Codes appear in your Admin Dashboard  
✅ You see everything in real-time!

---

## 🧪 Test Everything Locally

**Without hackathon website, test locally:**

### Test 1: Send Code
1. Open `vote.html` in browser
2. Enter email: `test@gmail.com`
3. Click "Send Verification Code"
4. **Check your Admin Dashboard** → Code appears instantly!

### Test 2: Verify Email
1. Copy code from dashboard
2. Go back to `vote.html`
3. Paste code and click "Verify Code"
4. **Dashboard updates** → Status becomes `✅ Verified`

---

## 📖 API Endpoints

### 1. Send Code
```bash
POST http://localhost:5000/send-code
Content-Type: application/json

{
  "email": "john@gmail.com"
}

Response:
{
  "success": true,
  "message": "Code sent to john@gmail.com",
  "code": "543210"
}
```

### 2. Verify Code
```bash
POST http://localhost:5000/verify-code
Content-Type: application/json

{
  "email": "john@gmail.com",
  "code": "543210"
}

Response:
{
  "success": true,
  "message": "Email verified successfully!"
}
```

### 3. Get All Codes (What Dashboard Uses)
```bash
GET http://localhost:5000/all-codes

Response:
{
  "total": 3,
  "codes": [
    {
      "email": "john@gmail.com",
      "code": "543210",
      "created_at": "2026-08-31 12:45:30.123456",
      "verified": true
    },
    ...
  ]
}
```

---

## 🛠️ Gmail Configuration

Already set up in `app.py`:
```python
SENDER_EMAIL = "misterhoye10@gmail.com"
APP_PASSWORD = "cplm ofts moox fmjd"
```

If you want to change sender email:
1. Get Gmail App Password from: https://myaccount.google.com/apppasswords
2. Update `app.py` lines 16-17

---

## 🐛 Troubleshooting

### ❌ "Server Offline" message on dashboard
**Solution:**
```bash
python app.py
```
Make sure Flask server is running in terminal!

### ❌ "Email not received"
**Solution:**
- Check spam folder
- Wait 5-10 seconds (email takes time)
- Verify email address exists
- Check `SENDER_EMAIL` is correct in `app.py`

### ❌ "Dashboard shows no codes"
**Solution:**
1. Is server running? (`python app.py`)
2. Is auto-refresh enabled? (checkbox on dashboard)
3. Did user actually send code? (check website)
4. Click "🔄 Refresh Now" manually

### ❌ "Cannot connect to localhost:5000"
**Solution:**
- Make sure port 5000 is not blocked
- No other app using port 5000
- Restart Flask server

---

## 📋 Checklist for Hackathon Integration

- [ ] Clone repository
- [ ] Install requirements: `pip install -r requirements.txt`
- [ ] Verify Gmail credentials in `app.py`
- [ ] Run `python app.py` (keep terminal open)
- [ ] Open `admin-dashboard.html` in browser
- [ ] Test by sending code to test email
- [ ] See code appear in dashboard
- [ ] Share server URL with hackathon team (if using ngrok)

---

## 🎓 For Your Teammate (If They Pull)

1. **Setup is same as above** (Steps 1-3)
2. **Their perspective:**
   - They run: `python app.py`
   - They open: `admin-dashboard.html`
   - They see: All codes being sent to all emails
3. **Your perspective:**
   - You do the same
   - You both see same data (shared database)
4. **Your hackathon site:**
   - Uses same backend
   - Both dashboards show same codes in real-time

---

## 📚 Project Structure

```
email-verification-system/
├── app.py                        # Flask backend
├── admin-dashboard.html          # Your control panel
├── vote.html                     # Voting page
├── index.html                    # Original verification page
├── requirements.txt              # Dependencies
├── verification.db               # Database (created automatically)
├── README.md                     # This file
└── VOTING_INTEGRATION_GUIDE.md   # Detailed integration guide
```

---

## 🔒 Security Notes

Before production:
- [ ] Use environment variables for credentials
- [ ] Enable HTTPS (not HTTP)
- [ ] Add rate limiting
- [ ] Add CAPTCHA
- [ ] Use PostgreSQL instead of SQLite
- [ ] Remove `debug=True` from app.py

---

## 🚀 What Happens When You Go Live

**Scenario:**
- Hackathon site: `https://hack-ai-thon.10alyticsbusiness.ca/vote`
- Your server: Remote or localhost + ngrok
- Your dashboard: `admin-dashboard.html` (on your PC)

**Timeline:**
```
12:45 → User enters email on hackathon site
12:45 → Code sent to their inbox
12:45 → You see code on your dashboard (instant!)
12:46 → User enters code to verify
12:46 → Dashboard shows: ✅ Verified
```

---

## ❓ FAQ

**Q: Do I need to host the website?**
A: No! Your server can be local. Use ngrok to bridge to internet.

**Q: Can I see all codes from hackathon?**
A: Yes! All codes go to your database. Dashboard shows everything.

**Q: How do I know which email sent what code?**
A: Database stores email + code together. Dashboard matches them.

**Q: Can multiple people use the dashboard?**
A: Yes! They need to run `python app.py` and open `admin-dashboard.html`.

**Q: Does the code expire?**
A: Yes! Codes expire after 10 minutes. Can be changed in `app.py` line 47.

---

## 📞 Quick Support

1. **Server won't start?** → Check Python installed, `pip install -r requirements.txt`
2. **No codes showing?** → Keep Flask running, refresh dashboard
3. **Email not sending?** → Check Gmail credentials, enable 2FA
4. **Dashboard offline?** → Start Flask server: `python app.py`

---

## 📄 License

MIT License - Free to use and modify!

---

**Happy Hacking! 🚀**

For questions or issues, check the code comments in `app.py` and `admin-dashboard.html`.
