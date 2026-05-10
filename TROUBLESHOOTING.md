# 🔧 Troubleshooting Guide

## Common Issues & Solutions

### Issue 1: API Key Error Still Showing

**Symptoms:** Frontend shows "Invalid or missing API key"

**Solutions:**

#### Check 1: Backend .env file
Make sure `backend/.env` has:
```env
API_KEYS=
```
(Empty, no spaces)

#### Check 2: Backend Restarted?
- Stop backend (`Ctrl+C`)
- Restart: `uvicorn main:app --reload`
- Check console for: "MediaPipe PoseLandmarker initialized successfully"

#### Check 3: Backend Running?
Visit: http://localhost:8000/health
Should return: `{"status":"healthy",...}`

---

### Issue 2: Frontend Can't Connect to Backend

**Symptoms:** Network error, connection refused

**Solutions:**

#### Check 1: Backend Running?
```bash
# Test backend
curl http://localhost:8000/health
```

#### Check 2: Frontend .env.local
Make sure `frontend/.env.local` has:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

#### Check 3: Restart Frontend
- Stop frontend (`Ctrl+C`)
- Restart: `npm.cmd run dev`

---

### Issue 3: MediaPipe Not Working

**Symptoms:** "MediaPipe PoseLandmarker not initialized"

**Solutions:**

#### Check 1: Model Downloaded?
Check if file exists: `backend/models/pose_landmarker_lite.task`

#### Check 2: Internet Connection
Model downloads on first run (needs internet)

#### Check 3: Check Backend Logs
Look for: "MediaPipe PoseLandmarker initialized successfully"

---

### Issue 4: Images Not Uploading

**Symptoms:** Can't select/upload images

**Solutions:**

#### Check 1: Browser Console
Press `F12` → Check Console tab for errors

#### Check 2: File Size
Images should be < 10MB

#### Check 3: File Format
Use JPEG or PNG images

---

## 🔍 Debug Steps

### Step 1: Test Backend
```bash
# In browser or terminal
curl http://localhost:8000/health
```

Expected: `{"status":"healthy","version":"1.0.0",...}`

### Step 2: Test API Endpoint
```bash
curl http://localhost:8000/api/v1/measure
```

Expected: Error about missing files (this is OK - means endpoint exists)

### Step 3: Check Frontend Console
1. Open frontend: http://localhost:3000
2. Press `F12` → Console tab
3. Try uploading images
4. Check for errors

### Step 4: Check Network Tab
1. Press `F12` → Network tab
2. Try uploading images
3. Look for `/api/measure` request
4. Check status code and response

---

## 🚨 Quick Fixes

### Fix 1: Restart Everything
```bash
# Terminal 1 - Backend
cd backend
# Press Ctrl+C to stop
uvicorn main:app --reload

# Terminal 2 - Frontend  
cd frontend
# Press Ctrl+C to stop
npm.cmd run dev
```

### Fix 2: Clear Browser Cache
- Press `Ctrl+Shift+Delete`
- Clear cache
- Refresh page (`Ctrl+F5`)

### Fix 3: Check Ports
- Backend: http://localhost:8000
- Frontend: http://localhost:3000
- Make sure nothing else is using these ports

---

## 📝 What to Check

1. ✅ Backend running? → http://localhost:8000/health
2. ✅ Frontend running? → http://localhost:3000
3. ✅ Backend .env has `API_KEYS=` (empty)?
4. ✅ Frontend .env.local has `NEXT_PUBLIC_API_URL=http://localhost:8000`?
5. ✅ Both servers restarted after config changes?
6. ✅ Browser console shows any errors?

---

## 🆘 Still Not Working?

Share:
1. What error message you see (exact text)
2. Browser console errors (F12 → Console)
3. Backend terminal output
4. What happens when you try to upload images
