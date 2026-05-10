# How to Run the Frontend

## 📍 Frontend Location

The frontend is located in: **`frontend/`** folder

```
My-app/
└── frontend/          ← Frontend is here!
    ├── app/
    ├── components/
    ├── package.json
    └── ...
```

## 🚀 Quick Start

### Step 1: Navigate to Frontend Folder
```bash
cd frontend
```

### Step 2: Install Dependencies (First Time Only)
```bash
npm install
```

### Step 3: Start the Frontend Server
```bash
npm run dev
```

### Step 4: Open in Browser
Visit: **http://localhost:3000**

## 📋 Complete Setup

### 1. Make sure backend is running first:
```bash
# In a separate terminal
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```
Backend should run on: **http://localhost:8000**

### 2. Configure Frontend (Optional)
Create `frontend/.env.local`:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
API_KEY=your-api-key  # Optional
```

### 3. Start Frontend:
```bash
cd frontend
npm install
npm run dev
```

## 🎨 What You'll See

The frontend includes:
- ✅ **Upload Interface** - Upload 4-angle photos
- ✅ **Results Display** - View measurements
- ✅ **3D Visualization** - See 3D avatar
- ✅ **Unit Conversion** - Switch between cm and inches

## 🔧 Troubleshooting

**Port 3000 already in use?**
```bash
# Use a different port
npm run dev -- -p 3001
```

**Can't connect to backend?**
- Make sure backend is running on port 8000
- Check `NEXT_PUBLIC_API_URL` in `.env.local`

**Dependencies not installed?**
```bash
cd frontend
npm install
```

## 📁 Frontend Structure

```
frontend/
├── app/
│   ├── page.tsx          # Main page
│   ├── api/measure/       # API proxy route
│   └── layout.tsx         # App layout
├── components/
│   ├── ImageUpload.tsx    # Upload component
│   ├── ResultsDisplay.tsx # Results component
│   └── Avatar3D.tsx      # 3D visualization
└── types/
    └── api.ts            # TypeScript types
```

## 🎯 Quick Commands

```bash
# Development
npm run dev

# Build for production
npm run build

# Start production server
npm start

# Lint code
npm run lint
```
