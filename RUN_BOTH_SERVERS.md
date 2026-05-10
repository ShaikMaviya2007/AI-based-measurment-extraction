# 🚀 How to Run Both Frontend and Backend

## ✅ Yes, You Need 2 Separate Terminals!

You need to run **both servers simultaneously** - one for backend, one for frontend.

---

## 📋 Step-by-Step Instructions

### **Terminal 1: Backend (FastAPI)**

1. Open **Terminal/PowerShell Window 1**
2. Navigate to backend:
   ```bash
   cd backend
   ```
3. Start backend server:
   ```bash
   uvicorn main:app --reload
   ```
4. You should see:
   ```
   INFO:     Uvicorn running on http://127.0.0.1:8000
   ```
5. **Keep this terminal open!** Don't close it.

---

### **Terminal 2: Frontend (Next.js)**

1. Open **Terminal/PowerShell Window 2** (NEW window!)
2. Navigate to frontend:
   ```bash
   cd frontend
   ```
3. Install dependencies (first time only):
   ```bash
   npm install
   ```
4. Start frontend server:
   ```bash
   npm run dev
   ```
5. You should see:
   ```
   ▲ Next.js 14.x.x
   - Local:        http://localhost:3000
   ```
6. **Keep this terminal open too!**

---

## 🌐 Access Your Application

Once both are running:

- **Frontend (Main App)**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

---

## 💡 Quick Visual Guide

```
┌─────────────────────────────────────┐
│   Terminal 1: Backend              │
│   ───────────────────────────────   │
│   cd backend                        │
│   uvicorn main:app --reload         │
│                                     │
│   ✅ Running on :8000              │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│   Terminal 2: Frontend              │
│   ───────────────────────────────   │
│   cd frontend                        │
│   npm run dev                        │
│                                     │
│   ✅ Running on :3000               │
└─────────────────────────────────────┘
```

---

## ⚠️ Important Notes

1. **Both must run at the same time** - Frontend needs backend to work
2. **Don't close either terminal** - Closing stops the server
3. **Use separate windows** - Can't run both in same terminal
4. **Backend must start first** - Start backend before frontend

---

## 🛑 To Stop Servers

- Press `Ctrl + C` in each terminal to stop that server
- Or just close the terminal window

---

## 🔄 Restarting

If you need to restart:

1. Stop both servers (`Ctrl + C` in each terminal)
2. Start backend first (Terminal 1)
3. Then start frontend (Terminal 2)

---

## ✅ Quick Commands Summary

### Terminal 1 (Backend):
```bash
cd backend
uvicorn main:app --reload
```

### Terminal 2 (Frontend):
```bash
cd frontend
npm install  # First time only
npm run dev
```

---

## 🎯 That's It!

Once both are running, open your browser and go to:
**http://localhost:3000**

You'll see the full application! 🎉
