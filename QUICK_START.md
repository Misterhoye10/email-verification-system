# 🚀 Quick Start Guide - Email Verification System

## 📥 For Your Teammate (Pulling the Repo)

### Step 1: Clone Repository
```bash
git clone https://github.com/Misterhoye10/email-verification-system.git
cd email-verification-system
```

### Step 2: Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run Flask Server (KEEP IT RUNNING!)
```bash
python app.py
```

You should see:
```
==================================================
🚀 Email Verification Server Starting...
==================================================
Sender Email: misterhoye10@gmail.com
Database: verification.db
Server: http://localhost:5000
==================================================
```

**⚠️ IMPORTANT: Keep this terminal open while testing!**

---

## 🎯 Testing Workflow (Step-by-Step)

### **Phase 1: Generate 100 Test Emails**

1. Open **`email-generator.html`** in your browser
   - Double-click the file OR drag into browser
   
2. Click **"🎯 Generate 100 Emails"**
   
3. You'll see 100 realistic emails like:
   ```
   john.smith@test.dev
   sarah.johnson@test.dev
   michael.brown@test.dev
   ... (100 total)
   ```

4. Click **"📋 Copy All"** to copy all emails

5. Share these emails with hackathon team (paste in email/message)

---

### **Phase 2: Monitor Codes Coming In (REAL-TIME)**

1. Open **`bulk-monitor.html`** in your browser
   
2. You'll see a live dashboard with:
   ```
   Codes Received: 0/100
   Verified: 0
   Pending: 0
   Waiting: 100
   ```

3. **WATCH LIVE** as hackathon site sends codes to your 100 emails!
   - Dashboard auto-refreshes every 2 seconds
   - Codes appear instantly
   - Each code shows the matching email
   - Status shows: ⏳ Pending → ✅ Verified

**Example of what you'll see:**
```
# | Email              | Code   | Status          | Time
1 | john.smith@...     | 543210 | ⏳ Pending      | 12:45:30
2 | sarah.johnson@...  | 987654 | ✅ Verified     | 12:46:15
3 | michael.brown@...  | 112233 | ⏳ Waiting      | -
```

---

### **Phase 3: Verify & Vote**

1. Pick ANY email + code from your monitor
   - Example: `john.smith@test.dev` + `543210`

2. Go to **`https://hack-ai-thon.10alyticsbusiness.ca/vote`**

3. Enter email & code you copied

4. Click "Verify Code"

5. Select a project & vote! 🗳️

6. **Your monitor updates**: Status changes to ✅ VERIFIED

---

## 📁 Files & Their Purpose

| File | What It Does | When to Use |
|------|--------------|------------|
| `app.py` | Python backend (sends emails, stores codes) | Keep running in terminal |
| `email-generator.html` | Generates 100 realistic test emails | 1st (generate emails) |
| `bulk-monitor.html` | Tracks all codes in real-time | 2nd (watch codes come in) |
| `admin-dashboard.html` | View all codes (simpler version) | Alternative to bulk-monitor |
| `vote.html` | Standalone voting page | If you want to host it |

---

## 🔄 The Full Flow (Visual)

```
┌─────────────────────────────────────────────────────────┐
│ YOUR COMPUTER (Local)                                   │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  Terminal 1:                  Browser 1:                │
│  python app.py ────────────→  bulk-monitor.html        │
│  (Server Running)             (See codes LIVE!)        │
│                                                         │
└─────────────────────────────────────────────────────────┘
                              ↑
                              │
                     (See codes appear)
                              │
┌─────────────────────────────────────────────────────────┐
│ HACKATHON SERVER (Remote)                               │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  https://hack-ai-thon.10alyticsbusiness.ca/vote        │
│                                                         │
│  User enters: john.smith@test.dev                       │
│  Code 543210 sent to this email ──────────→ Your server │
│                                                         │
│  Your dashboard shows it instantly! ✨                 │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

## 🎓 Understanding the System

### **How Codes are Synced?**

1. **Hackathon site sends code** to email address
2. **Your server receives it**, stores in database
3. **Your dashboard polls server** every 2 seconds
4. **Dashboard shows code** + matching email
5. **You copy code** and use on hackathon site

**Everything is synced because:**
- ✅ Codes stored with email in database
- ✅ Dashboard reads from database every 2 seconds
- ✅ Same data shown on your monitor
- ✅ Real-time sync!

### **Security & Matching:**

- Each code is **linked to one email**
- Example: Code `543210` only works with `john.smith@test.dev`
- If someone tries different email → **REJECTED** ❌
- Your monitor shows this matching clearly

---

## 🐛 Common Issues & Solutions

### ❌ "Server Offline" on dashboard
**Fix:** 
```bash
python app.py
```
Make sure server is running in terminal!

### ❌ "No codes showing up"
**Check:**
1. Is `python app.py` running? 
2. Is auto-refresh enabled? (checkbox should be checked)
3. Did hackathon team actually send codes?
4. Click "🔄 Refresh Now" manually

### ❌ "Can't connect to localhost:5000"
**Fix:**
- Restart Flask server
- Check port 5000 not in use
- Firewall might be blocking it

### ❌ "Emails not being generated"
**Fix:**
- Refresh `email-generator.html` page
- Click "🎯 Generate 100 Emails" again
- Check browser console for errors (F12)

---

## ✅ Testing Checklist

- [ ] Cloned repository
- [ ] Installed requirements: `pip install -r requirements.txt`
- [ ] Running `python app.py` (terminal open)
- [ ] Opened `email-generator.html`
- [ ] Generated 100 emails
- [ ] Copied all emails
- [ ] Opened `bulk-monitor.html`
- [ ] Shared emails with hackathon team
- [ ] Codes appearing in monitor as they're sent
- [ ] Copied a code from monitor
- [ ] Went to hackathon site
- [ ] Entered email + code
- [ ] Successfully verified
- [ ] Successfully voted
- [ ] Monitor shows ✅ VERIFIED

---

## 📞 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| Server won't start | Check Python installed: `python --version` |
| ModuleNotFoundError | Run: `pip install -r requirements.txt` |
| No codes showing | Restart server and refresh monitor |
| Can't connect to server | Check port 5000 not blocked by firewall |
| Emails not generated | Refresh page and try again |

---

## 🎯 What's Happening Behind the Scenes?

### When Hackathon Sends Code:
```
1. Hackathon site: POST /send-code 
   → Email: john.smith@test.dev
   → Your server generates: 543210
   
2. Your server:
   → Sends email to john.smith@test.dev
   → Stores in database: {email, code, timestamp}
   
3. Your monitor:
   → Every 2 seconds: GET /all-codes
   → Receives: [all codes from database]
   → Displays on screen
   
4. You see: john.smith@test.dev | 543210 | ⏳ Pending
```

### When You Verify:
```
1. You enter email + code on hackathon site
2. Hackathon site: POST /verify-code
   → Email: john.smith@test.dev
   → Code: 543210
   
3. Your server:
   → Checks if code matches email in database
   → If YES → Mark as verified ✅
   
4. Your monitor:
   → Updates: Status changes to ✅ VERIFIED
```

---

## 🚀 You're Ready!

Everything is set up and ready to go! 

**Just remember:**
1. Keep `python app.py` running
2. Open `email-generator.html` → Generate emails
3. Open `bulk-monitor.html` → Watch codes come in
4. Go to hackathon site → Verify & vote

**That's it! Happy testing! 🎉**

---

## 📖 For More Details

- See **README.md** for full documentation
- See **VOTING_INTEGRATION_GUIDE.md** for advanced setup
- Check code comments in `app.py` for backend details

---

**Questions? Check the README or review this guide again!** ✅
