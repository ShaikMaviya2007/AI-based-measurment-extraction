# Fix: npm Script Execution Policy Error

## Problem
```
npm : File C:\Program Files\nodejs\npm.ps1 cannot be loaded because running scripts is disabled
```

This is a Windows PowerShell security feature blocking npm.

---

## ✅ Solution 1: Change Execution Policy (Recommended)

### Step 1: Open PowerShell as Administrator
1. Press `Windows Key + X`
2. Select **"Windows PowerShell (Admin)"** or **"Terminal (Admin)"**
3. Click "Yes" when prompted

### Step 2: Run This Command
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Step 3: Type `Y` and press Enter

### Step 4: Try npm again
```bash
cd frontend
npm install
```

---

## ✅ Solution 2: Use Command Prompt Instead

If you don't want to change PowerShell settings:

1. Press `Windows Key + R`
2. Type `cmd` and press Enter
3. Navigate to frontend:
   ```bash
   cd C:\Users\ShaikMaviya\My-app\frontend
   ```
4. Run npm:
   ```bash
   npm install
   ```

Command Prompt doesn't have this restriction!

---

## ✅ Solution 3: Bypass for Single Command

Run this in PowerShell (no admin needed):
```powershell
powershell -ExecutionPolicy Bypass -Command "npm install"
```

---

## ✅ Solution 4: Use Git Bash (If Installed)

If you have Git installed:
1. Open Git Bash
2. Navigate to frontend:
   ```bash
   cd /c/Users/ShaikMaviya/My-app/frontend
   ```
3. Run npm:
   ```bash
   npm install
   ```

---

## 🎯 Quick Fix (Easiest)

**Just use Command Prompt instead of PowerShell:**

1. Open Command Prompt (`cmd`)
2. Run:
   ```bash
   cd C:\Users\ShaikMaviya\My-app\frontend
   npm install
   npm run dev
   ```

---

## 📝 What Each Solution Does

| Solution | Difficulty | Permanent Fix? |
|----------|-----------|----------------|
| Change Execution Policy | Easy | ✅ Yes |
| Use Command Prompt | Very Easy | ✅ Yes (use cmd always) |
| Bypass Single Command | Easy | ❌ No (one-time) |
| Use Git Bash | Easy | ✅ Yes (if you have Git) |

---

## 💡 Recommendation

**For development, use Solution 1** (Change Execution Policy) - it's the proper fix and allows npm to work normally in PowerShell.

**Or use Solution 2** (Command Prompt) - simplest, no admin needed!

---

## ✅ After Fixing

Once npm works, continue with:
```bash
cd frontend
npm install
npm run dev
```

Then open: **http://localhost:3000**
