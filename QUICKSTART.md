# Quick Start Guide

Get the Body Measurement API up and running in 5 minutes!

## 🚀 Step 1: Backend Setup

```bash
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env and add your API keys (optional for development)

# Start the API server
uvicorn main:app --reload
```

Backend runs at: **http://localhost:8000**
API Docs: **http://localhost:8000/docs**

## 🎨 Step 2: Frontend Demo (Optional)

```bash
cd frontend

# Install dependencies
npm install

# Create .env.local
cp .env.local.example .env.local
# Edit .env.local and set NEXT_PUBLIC_API_URL=http://localhost:8000

# Start Next.js dev server
npm run dev
```

Frontend runs at: **http://localhost:3000**

## 🧪 Step 3: Test the API

### Using cURL:
```bash
curl -X POST http://localhost:8000/api/v1/measure \
  -H "X-API-Key: your-api-key" \
  -F "front=@front.jpg" \
  -F "side=@side.jpg" \
  -F "back=@back.jpg" \
  -F "top=@top.jpg" \
  -F "height_cm=175"
```

### Using JavaScript SDK:
```typescript
import { BodyMeasureAPI } from './sdk/javascript';

const api = new BodyMeasureAPI('your-api-key', 'http://localhost:8000');

const result = await api.measure({
  front: frontImageFile,
  side: sideImageFile,
  back: backImageFile,
  top: topImageFile,
  height_cm: 175,
});

console.log(result.measurements);
```

## 📋 What You Get

- ✅ RESTful API with OpenAPI docs
- ✅ API key authentication
- ✅ Rate limiting (10 req/min for measurements)
- ✅ Webhook support for async processing
- ✅ Session management
- ✅ Frontend demo app
- ✅ JavaScript/TypeScript SDK
- ✅ Integration examples

## 🔧 Configuration

### Backend (.env)
```env
API_KEYS=key1,key2,key3  # Comma-separated API keys
WEBHOOK_BASE_URL=https://your-app.com  # Optional
OPENAI_API_KEY=sk-...  # Optional, for GPT-4 Vision
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
API_KEY=your-api-key  # Optional
```

## 📚 Next Steps

1. **View API Documentation**: http://localhost:8000/docs
2. **Read Integration Guide**: See `INTEGRATION_GUIDE.md`
3. **Check Examples**: See `examples/` folder
4. **Deploy**: See deployment section in `README.md`

## 🆘 Troubleshooting

**Backend won't start?**
- Check Python version: `python --version` (need 3.11+)
- Install dependencies: `pip install -r requirements.txt`

**Frontend can't connect?**
- Check `NEXT_PUBLIC_API_URL` in `.env.local`
- Ensure backend is running on port 8000
- Check CORS settings if accessing from different origin

**API returns 401?**
- Add API key to request header: `X-API-Key: your-key`
- Or configure `API_KEYS` in backend `.env` (leave empty for dev mode)

**Rate limit exceeded?**
- Default: 10 requests/minute per IP
- Adjust in `backend/main.py` if needed

## 🎯 Ready to Integrate?

See `INTEGRATION_GUIDE.md` for complete integration instructions for:
- React/Next.js
- Vue.js
- React Native
- Flutter
- Python
- And more!
