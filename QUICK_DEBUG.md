# 🔍 Quick Debug Guide

## What's Not Working?

Please tell me:
1. **What error message** do you see? (exact text)
2. **Where** do you see it? (Frontend page? Backend terminal?)
3. **What happens** when you try to upload images?

---

## 🚀 Quick Tests

### Test 1: Is Backend Running?

Open browser and visit: **http://localhost:8000/health**

**Expected:** Should see JSON like:
```json
{"status":"healthy","version":"1.0.0","timestamp":"..."}
```

**If error:** Backend not running → Start it:
```bash
cd backend
uvicorn main:app --reload
```

---

### Test 2: Is Frontend Running?

Open browser and visit: **http://localhost:3000**

**Expected:** Should see the upload page

**If error:** Frontend not running → Start it:
```bash
cd frontend
npm.cmd run dev
```

---

### Test 3: Check Browser Console

1. Open frontend: http://localhost:3000
2. Press `F12` (opens Developer Tools)
3. Click **Console** tab
4. Try uploading images
5. **Copy any red error messages** and share them

---

### Test 4: Check Network Requests

1. Open frontend: http://localhost:3000
2. Press `F12` → **Network** tab
3. Try uploading images
4. Look for `/api/measure` request
5. Click it → Check **Response** tab
6. **Copy the error message** if any

---

## 🔧 Common Fixes

### Fix 1: Restart Both Servers

**Backend:**
```bash
# Stop (Ctrl+C)
cd backend
uvicorn main:app --reload
```

**Frontend:**
```bash
# Stop (Ctrl+C)
cd frontend
npm.cmd run dev
```

---

### Fix 2: Check Backend .env

Make sure `backend/.env` has:
```env
API_KEYS=
```
(Empty, no value)

Then **restart backend**.

---

### Fix 3: Check Frontend .env.local

Make sure `frontend/.env.local` has:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

Then **restart frontend**.

---

## 🆘 Run Test Script

I created a test script. Run it:

```bash
python test-backend.py
```

This will check if backend is working correctly.

---

## 📋 Checklist

- [ ] Backend running? → http://localhost:8000/health
- [ ] Frontend running? → http://localhost:3000
- [ ] Backend .env has `API_KEYS=` (empty)?
- [ ] Frontend .env.local has `NEXT_PUBLIC_API_URL=http://localhost:8000`?
- [ ] Both servers restarted after config changes?
- [ ] Browser console shows errors? (F12 → Console)

---

## 💬 Share Details

Please share:
1. Exact error message
2. Browser console errors (F12 → Console)
3. Backend terminal output
4. What happens when you click "Get Measurements"

This will help me fix it faster! 🚀
