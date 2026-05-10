# Architecture Overview

## API-First Design

This platform is built as an **API-first microservice** that can be integrated into any webapp or mobile app.

```
┌─────────────────────────────────────────────────────────────┐
│                    Your Webapp/Mobile App                   │
│  (React, Vue, React Native, Flutter, iOS, Android, etc.)   │
└───────────────────────┬─────────────────────────────────────┘
                        │
                        │ HTTP/REST API
                        │ (X-API-Key Authentication)
                        │
┌───────────────────────▼─────────────────────────────────────┐
│              Body Measurement API Service                   │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  FastAPI Backend                                      │  │
│  │  - API Key Authentication                            │  │
│  │  - Request Validation                                │  │
│  │  - Session Management                                │  │
│  └──────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  AI Processing Engine                                │  │
│  │  - MediaPipe Pose Detection                          │  │
│  │  - 3D Keypoint Triangulation                         │  │
│  │  - Measurement Calculation                           │  │
│  │  - OpenAI Vision (Optional Refinement)               │  │
│  └──────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Webhook System                                       │  │
│  │  - Async Processing                                  │  │
│  │  - Callback Notifications                           │  │
│  └──────────────────────────────────────────────────────┘  │
└───────────────────────┬─────────────────────────────────────┘
                        │
                        │ (Optional)
                        │
┌───────────────────────▼─────────────────────────────────────┐
│              Your Webhook Handler                           │
│  (Receive async measurement results)                        │
└─────────────────────────────────────────────────────────────┘
```

## Integration Flow

### 1. Synchronous Flow
```
Your App → POST /api/v1/measure → Process → Return Results
```

### 2. Asynchronous Flow (with Webhook)
```
Your App → POST /api/v1/measure (with webhook_url)
         → Return session_id immediately
         → Process in background
         → POST to your webhook_url when complete
```

## API Endpoints

### Core Endpoints
- `POST /api/v1/measure` - Extract measurements
- `GET /api/v1/sessions/{id}` - Get session
- `GET /api/v1/sessions` - List sessions
- `GET /health` - Health check

### Documentation
- `GET /docs` - Swagger UI
- `GET /redoc` - ReDoc
- `GET /openapi.json` - OpenAPI spec

## Authentication

API Key-based authentication:
```
X-API-Key: your-api-key-here
```

Configure keys in `.env`:
```env
API_KEYS=key1,key2,key3
```

## SDK Support

### Available SDKs
- ✅ JavaScript/TypeScript (`sdk/javascript/`)
- 📝 Python (coming soon)
- 📝 Swift (coming soon)
- 📝 Kotlin (coming soon)

### Example Integrations
- React/Next.js (`examples/react-integration.tsx`)
- React Native (`examples/mobile-integration.ts`)
- Flutter (`examples/mobile-integration.ts`)
- Webhook Handler (`examples/webhook-handler.ts`)

## Data Flow

### Request
```json
{
  "front": File,
  "side": File,
  "back": File,
  "top": File,
  "height_cm": 175,
  "gender": "male" (optional),
  "webhook_url": "https://..." (optional)
}
```

### Response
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

## Deployment

### Development
```bash
uvicorn main:app --reload
```

### Production
- Docker container
- Cloud platforms (Render, Railway, AWS, GCP, Azure)
- Load balancer for scaling
- Redis for session storage (optional)

## Security

- ✅ API Key authentication
- ✅ CORS configuration
- ✅ Input validation
- ✅ Error handling
- 🔄 Rate limiting (recommended)
- 🔄 Request signing (optional)

## Scalability

- Stateless API design
- Horizontal scaling supported
- Background processing for webhooks
- Session storage (in-memory → Redis → Database)
