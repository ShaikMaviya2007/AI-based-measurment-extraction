# 🌐 Localhost URLs - Where to Access Everything

## 🎨 Frontend Application (Main UI)

**URL:** http://localhost:3000

This is where you'll see the **complete application** with:
- ✅ Image upload interface
- ✅ Measurement results
- ✅ 3D visualization
- ✅ All UI components

**To start:**
```bash
cd frontend
npm install  # First time only
npm run dev
```

---

## 🔧 Backend API

**URL:** http://localhost:8000

This is the API server (backend only, no UI)

**To start:**
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

---

## 📚 API Documentation (Interactive)

**URL:** http://localhost:8000/docs

**Swagger UI** - Interactive API documentation where you can:
- ✅ Test API endpoints
- ✅ See request/response formats
- ✅ Try the API directly in browser

**Alternative docs:** http://localhost:8000/redoc (ReDoc style)

---

## 🏥 Health Check

**URL:** http://localhost:8000/health

Check if backend API is running

---

## 📋 Quick Reference

| Service | URL | What It Is |
|---------|-----|------------|
| **Frontend App** | http://localhost:3000 | Main application UI |
| **Backend API** | http://localhost:8000 | API server |
| **API Docs** | http://localhost:8000/docs | Interactive API documentation |
| **Health Check** | http://localhost:8000/health | API status check |

---

## 🚀 Complete Setup Steps

### 1. Start Backend (Terminal 1)
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```
✅ Backend running at: **http://localhost:8000**

### 2. Start Frontend (Terminal 2)
```bash
cd frontend
npm install  # First time only
npm run dev
```
✅ Frontend running at: **http://localhost:3000**

### 3. Open Browser
Visit: **http://localhost:3000** to see the full application!

---

## 🎯 What You'll See at Each URL

### http://localhost:3000 (Frontend)
- Beautiful UI with image upload
- 4-angle photo upload interface
- Measurement results display
- 3D avatar visualization
- Complete user experience

### http://localhost:8000/docs (API Docs)
- Swagger UI interface
- API endpoint list
- Try API directly
- Request/response examples
- No UI, just API testing

### http://localhost:8000 (Backend)
- JSON response only
- No visual interface
- Just the API server

---

## ⚠️ Important Notes

1. **Backend must run first** - Frontend needs backend to work
2. **Both run simultaneously** - Use 2 terminal windows
3. **Port conflicts?** - If port 3000 or 8000 is busy, change ports:
   - Frontend: `npm run dev -- -p 3001`
   - Backend: `uvicorn main:app --port 8001`

---

## 🎉 Summary

**To see the whole application:**
👉 **http://localhost:3000**

Make sure both backend and frontend are running!
