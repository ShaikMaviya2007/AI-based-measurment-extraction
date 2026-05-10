# AI Body Measurement API - Connect to Any Webapp or App

A **API-first microservice** that extracts accurate body measurements from 4-angle photos using AI. Designed to be integrated into **any webapp or mobile app**.

## 🌟 Key Features

- ✅ **RESTful API** - Standard HTTP endpoints
- ✅ **API Key Authentication** - Secure access control
- ✅ **Webhook Support** - Async processing callbacks
- ✅ **CORS Enabled** - Cross-origin requests supported
- ✅ **SDK Available** - JavaScript/TypeScript client library
- ✅ **Multiple Integrations** - React, Vue, React Native, Flutter examples
- ✅ **OpenAPI Docs** - Interactive API documentation

## 📁 Project Structure

```
body-measure-app/
├── backend/           # FastAPI API service
├── sdk/              # Client SDKs
│   └── javascript/   # JavaScript/TypeScript SDK
├── examples/         # Integration examples
│   ├── react-integration.tsx
│   ├── mobile-integration.ts
│   └── webhook-handler.ts
├── frontend/         # Optional Next.js demo (if needed)
├── README.md
├── INTEGRATION_GUIDE.md
└── ARCHITECTURE.md
```

## 🛠️ Tech Stack

- **API**: FastAPI (Python) - RESTful microservice
- **AI/ML**: MediaPipe, OpenCV, OpenAI Vision (optional)
- **SDK**: JavaScript/TypeScript client library
- **Frontend Examples**: React, Vue, React Native, Flutter
- **Deployment**: Any cloud provider (Render, Railway, AWS, etc.)

## 🚀 Quick Start

### 1. Start Backend API

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

API runs at: `http://localhost:8000`
Docs at: `http://localhost:8000/docs`

### 2. Use in Your App

**JavaScript/TypeScript:**
```bash
cd sdk/javascript
npm install
npm run build
```

```typescript
import { BodyMeasureAPI } from '@bodymeasure/api-client';

const api = new BodyMeasureAPI('your-api-key', 'http://localhost:8000');

const result = await api.measure({
  front: frontImageFile,
  side: sideImageFile,
  back: backImageFile,
  top: topImageFile,
  height_cm: 175,
});
```

**cURL:**
```bash
curl -X POST http://localhost:8000/api/v1/measure \
  -H "X-API-Key: your-api-key" \
  -F "front=@front.jpg" \
  -F "side=@side.jpg" \
  -F "back=@back.jpg" \
  -F "top=@top.jpg" \
  -F "height_cm=175"
```

## 📋 Features

- ✅ **4-Angle Image Upload** - Front, back, left, right photos
- ✅ **AI Pose Detection** - MediaPipe for accurate keypoint extraction
- ✅ **Measurement Extraction** - Chest, waist, hip, height, and more
- ✅ **API Key Auth** - Secure authentication for third-party access
- ✅ **Webhook Support** - Async processing with callbacks
- ✅ **Session Management** - Track measurement sessions
- ✅ **Multiple SDKs** - JavaScript, React, React Native, Flutter examples

## 🔧 Environment Variables

### Backend (.env)
```env
API_KEYS=your-api-key-1,your-api-key-2
WEBHOOK_BASE_URL=https://your-app.com
OPENAI_API_KEY=sk-...  # Optional, for GPT-4 Vision refinement
```

## 📚 Documentation

- **[Integration Guide](./INTEGRATION_GUIDE.md)** - Complete guide to connect any app
- **[Approach Comparison](./APPROACH_COMPARISON.md)** - MVP vs Full Platform
- **[API Documentation](http://localhost:8000/docs)** - Interactive Swagger UI
- **[Examples](./examples/)** - React, React Native, Flutter integration examples

## 🎯 Development Roadmap

- [x] API-first architecture
- [x] API key authentication
- [x] RESTful endpoints
- [x] Webhook support
- [x] JavaScript SDK
- [x] Integration examples
- [ ] Rate limiting
- [ ] Usage analytics
- [ ] Additional SDKs (Python, Swift, Kotlin)

## 📝 License

MIT
