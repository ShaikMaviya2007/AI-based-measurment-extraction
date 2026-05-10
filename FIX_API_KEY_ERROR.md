# Fix: "Invalid or missing API key" Error

## Problem
Frontend shows error: **"Invalid or missing API key. Include X-API-Key header."**

## ✅ Solution: Disable API Key for Development

The backend requires an API key, but for development, we can disable it.

---

## 🔧 Fix Option 1: Update Backend .env (Recommended)

Edit `backend/.env` file:

```env
# Leave API_KEYS empty for development (allows all requests)
API_KEYS=

# Or comment it out:
# API_KEYS=your-api-key-1,your-api-key-2
```

Then **restart the backend server**.

---

## 🔧 Fix Option 2: Set API Key in Frontend

Edit `frontend/.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
API_KEY=dev-key-123
```

Then edit `backend/.env`:

```env
API_KEYS=dev-key-123
```

**Restart both servers.**

---

## 🔧 Fix Option 3: Update Backend Code (Quick Fix)

The backend should already allow requests when API_KEYS is empty, but let's make sure.

Check `backend/main.py` line 132:
```python
if not API_KEYS or API_KEYS == [""]:
    return True  # Allow all requests
```

This should work. The issue might be that `.env` has `API_KEYS=` with a space or something.

---

## ✅ Quick Fix Steps

1. **Open `backend/.env`**
2. **Make sure it says:**
   ```env
   API_KEYS=
   ```
   (Empty, no spaces)

3. **Restart backend:**
   ```bash
   # Stop backend (Ctrl+C)
   # Then restart:
   cd backend
   uvicorn main:app --reload
   ```

4. **Try frontend again** - Error should be gone!

---

## 🎯 What's Happening

- Backend checks for API key in header
- If `API_KEYS` is empty in `.env`, it should allow all requests
- But if `.env` has `API_KEYS=` with a value, it requires that key
- Frontend isn't sending the key, so it fails

---

## ✅ After Fix

Once fixed, you should be able to:
- Upload images ✅
- Get measurements ✅
- See results ✅
