# 🔄 How to Restart Backend

## Current Status
✅ Backend is running, but needs restart to apply API key fix

---

## 🔄 Restart Steps

### Option 1: Stop and Restart (Recommended)

1. **In the backend terminal**, press `Ctrl + C` to stop the server
2. **Wait for it to stop** (you'll see the prompt again)
3. **Restart:**
   ```bash
   uvicorn main:app --reload
   ```
   (No need to `cd backend` - you're already there!)

---

### Option 2: Just Restart

Since you're already in `backend` directory, just:
1. Press `Ctrl + C` to stop
2. Run: `uvicorn main:app --reload`

---

## ✅ After Restart

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
MediaPipe PoseLandmarker initialized successfully
```

Then try the frontend again - the API key error should be gone!

---

## 💡 Note

The `cd backend` error happened because you're **already in the backend folder**.
- Current location: `C:\Users\ShaikMaviya\My-app\backend` ✅
- No need to `cd` again!

---

## 🎯 Quick Commands

**If you're in backend folder:**
```bash
uvicorn main:app --reload
```

**If you're in project root:**
```bash
cd backend
uvicorn main:app --reload
```
