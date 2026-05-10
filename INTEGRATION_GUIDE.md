# Integration Guide - Connect to Any Webapp or App

This API is designed to be integrated into **any webapp or mobile app**. Follow this guide to get started.

## 🚀 Quick Start

### 1. Get Your API Key

Set up API keys in your backend `.env`:
```env
API_KEYS=your-secret-key-1,your-secret-key-2
```

### 2. Install SDK (JavaScript/TypeScript)

```bash
cd sdk/javascript
npm install
npm run build
```

### 3. Use in Your App

```typescript
import { BodyMeasureAPI } from '@bodymeasure/api-client';

const api = new BodyMeasureAPI('your-api-key', 'https://api.yourdomain.com');

const result = await api.measure({
  front: frontImageFile,
  side: sideImageFile,
  back: backImageFile,
  top: topImageFile,
  height_cm: 175,
});
```

## 📡 API Endpoints

### Base URL
```
Production: https://api.yourdomain.com
Development: http://localhost:8000
```

### Authentication
Include API key in header:
```
X-API-Key: your-api-key-here
```

### Endpoints

#### 1. Health Check
```http
GET /health
```

#### 2. Extract Measurements
```http
POST /api/v1/measure
Content-Type: multipart/form-data
X-API-Key: your-api-key

Form Data:
- front: File (image)
- side: File (image)
- back: File (image)
- top: File (image)
- height_cm: number (required)
- gender: string (optional)
- webhook_url: string (optional)
```

**Response:**
```json
{
  "session_id": "uuid",
  "status": "completed",
  "measurements": {
    "chest": 95.5,
    "waist": 82.3,
    "hip": 98.7,
    "height": 175.0
  },
  "confidence": 0.92,
  "avatar_data": { ... },
  "created_at": "2024-01-01T00:00:00",
  "completed_at": "2024-01-01T00:00:01"
}
```

#### 3. Get Session
```http
GET /api/v1/sessions/{session_id}
X-API-Key: your-api-key
```

#### 4. List Sessions
```http
GET /api/v1/sessions?limit=10
X-API-Key: your-api-key
```

## 🔗 Integration Examples

### React/Next.js
See: `examples/react-integration.tsx`

### React Native
See: `examples/mobile-integration.ts`

### Flutter
See: `examples/mobile-integration.ts` (Dart code in comments)

### Vue.js
```javascript
import { BodyMeasureAPI } from '@bodymeasure/api-client';

export default {
  data() {
    return {
      api: new BodyMeasureAPI('your-api-key'),
      measurements: null,
    };
  },
  methods: {
    async measure() {
      this.measurements = await this.api.measure({
        front: this.frontImage,
        side: this.sideImage,
        back: this.backImage,
        top: this.topImage,
        height_cm: 175,
      });
    },
  },
};
```

### Vanilla JavaScript
```javascript
const formData = new FormData();
formData.append('front', frontFile);
formData.append('side', sideFile);
formData.append('back', backFile);
formData.append('top', topFile);
formData.append('height_cm', '175');

fetch('https://api.yourdomain.com/api/v1/measure', {
  method: 'POST',
  headers: {
    'X-API-Key': 'your-api-key',
  },
  body: formData,
})
  .then(res => res.json())
  .then(data => console.log(data));
```

### Python
```python
import requests

files = {
    'front': open('front.jpg', 'rb'),
    'side': open('side.jpg', 'rb'),
    'back': open('back.jpg', 'rb'),
    'top': open('top.jpg', 'rb'),
}
data = {'height_cm': 175}

response = requests.post(
    'https://api.yourdomain.com/api/v1/measure',
    files=files,
    data=data,
    headers={'X-API-Key': 'your-api-key'}
)

print(response.json())
```

### cURL
```bash
curl -X POST https://api.yourdomain.com/api/v1/measure \
  -H "X-API-Key: your-api-key" \
  -F "front=@front.jpg" \
  -F "side=@side.jpg" \
  -F "back=@back.jpg" \
  -F "top=@top.jpg" \
  -F "height_cm=175"
```

## 🔔 Webhooks (Async Processing)

For async processing, provide a `webhook_url`:

```typescript
const result = await api.measure({
  front: frontImage,
  side: sideImage,
  back: backImage,
  top: topImage,
  height_cm: 175,
  webhook_url: 'https://your-app.com/webhooks/measurements',
});
```

Your webhook will receive:
```json
{
  "session_id": "uuid",
  "status": "completed",
  "measurements": { ... },
  "confidence": 0.92,
  "timestamp": "2024-01-01T00:00:00"
}
```

See: `examples/webhook-handler.ts`

## 🌐 CORS Configuration

The API allows all origins by default (development). For production, configure in `backend/main.py`:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com", "https://app.yourdomain.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## 📊 Rate Limiting

Add rate limiting (example with slowapi):

```python
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

@app.post("/api/v1/measure")
@limiter.limit("10/minute")
async def extract_measurements(...):
    ...
```

## 🔒 Security Best Practices

1. **API Keys**: Store securely, rotate regularly
2. **HTTPS**: Always use HTTPS in production
3. **Rate Limiting**: Implement rate limits per API key
4. **Input Validation**: Validate image sizes/types
5. **Error Handling**: Don't expose internal errors

## 📚 API Documentation

Interactive docs available at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
- OpenAPI JSON: `http://localhost:8000/openapi.json`

## 🆘 Support

- Check API health: `GET /health`
- View logs: Check server console
- Test endpoints: Use Swagger UI at `/docs`

## 🚀 Deployment

### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Production (Docker)
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Environment Variables
```env
API_KEYS=key1,key2
WEBHOOK_BASE_URL=https://your-app.com
OPENAI_API_KEY=sk-... (optional)
```
