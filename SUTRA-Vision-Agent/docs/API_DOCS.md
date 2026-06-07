# 🌐 SUTRA Vision Agent - API Documentation

## Base URLs

- **Production**: `https://api.sutra-vision-agent.com`
- **Development**: `http://localhost:3000`
- **WebSocket**: `ws://localhost:3001`

---

## 🔐 Authentication

All API endpoints require JWT token in header (except public endpoints).

### Register User
```http
POST /api/auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword",
  "name": "User Name"
}

Response 201:
{
  "success": true,
  "user": {
    "id": "user_id",
    "email": "user@example.com",
    "name": "User Name"
  },
  "token": "jwt_token_here"
}
```

### Login
```http
POST /api/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "securepassword"
}

Response 200:
{
  "success": true,
  "token": "jwt_token_here",
  "user": { ... }
}
```

---

## 💡 Guidance Endpoints

### Ask Guidance
```http
POST /api/guidance/ask
Authorization: Bearer {token}
Content-Type: application/json

{
  "query": "How do I learn React?",
  "context": {
    "domain": "coding",
    "level": "beginner"
  }
}

Response 200:
{
  "success": true,
  "guidance": "Step-by-step guidance text...",
  "steps": [
    "Step 1: ...",
    "Step 2: ..."
  ],
  "references": ["link1", "link2"]
}
```

### Get Step-by-Step Guidance
```http
POST /api/guidance/step-by-step
Authorization: Bearer {token}
Content-Type: application/json

{
  "task": "Setup React project",
  "currentStep": 1
}

Response 200:
{
  "success": true,
  "currentStep": 1,
  "totalSteps": 5,
  "instruction": "First, install Node.js...",
  "code": "npm create vite@latest my-app",
  "tips": ["Tip 1", "Tip 2"]
}
```

---

## 📈 Trading Endpoints

### Get Markets
```http
GET /api/trading/markets
Authorization: Bearer {token}

Response 200:
{
  "success": true,
  "markets": [
    {
      "symbol": "BTC",
      "name": "Bitcoin",
      "price": 43250.50,
      "change": 2.5
    },
    ...
  ]
}
```

### Analyze Market
```http
POST /api/trading/analysis
Authorization: Bearer {token}
Content-Type: application/json

{
  "symbol": "BTC",
  "timeframe": "4h",
  "indicators": ["RSI", "MACD", "SMA"]
}

Response 200:
{
  "success": true,
  "symbol": "BTC",
  "price": 43250.50,
  "sentiment": "bullish",
  "signals": {
    "rsi": 65,
    "macd": "bullish_crossover",
    "sma": "above_200"
  },
  "recommendation": "BUY with stop loss at 42500"
}
```

### Get Trade Signals
```http
GET /api/trading/signals
Authorization: Bearer {token}

Response 200:
{
  "success": true,
  "signals": [
    {
      "symbol": "BTC",
      "type": "BUY",
      "entryPrice": 43000,
      "stopLoss": 42500,
      "target": 45000,
      "confidence": 0.85
    }
  ]
}
```

---

## 💾 Memory Endpoints

### Get User Memory
```http
GET /api/memory
Authorization: Bearer {token}

Response 200:
{
  "success": true,
  "memory": [
    {
      "id": "mem_1",
      "type": "learning",
      "content": "User prefers visual examples",
      "created": "2024-01-15T10:00:00Z"
    }
  ],
  "totalEntries": 25
}
```

### Add to Memory
```http
POST /api/memory/add
Authorization: Bearer {token}
Content-Type: application/json

{
  "type": "learning",
  "content": "User struggled with async/await",
  "tags": ["javascript", "async"]
}

Response 201:
{
  "success": true,
  "id": "mem_new_id",
  "message": "Added to memory"
}
```

### Delete Memory Entry
```http
DELETE /api/memory/{memory_id}
Authorization: Bearer {token}

Response 200:
{
  "success": true,
  "message": "Memory entry deleted"
}
```

---

## 👁️ Vision Endpoints

### Capture Screen
```http
POST /api/vision/capture
Authorization: Bearer {token}
Content-Type: multipart/form-data

(binary image data)

Response 200:
{
  "success": true,
  "imageUrl": "/images/screen_123.png",
  "width": 1920,
  "height": 1080
}
```

### Analyze Screen
```http
POST /api/vision/analyze
Authorization: Bearer {token}
Content-Type: multipart/form-data

(binary image data)

Response 200:
{
  "success": true,
  "detections": [
    {
      "object": "error_message",
      "location": { "x": 100, "y": 200, "width": 300, "height": 100 },
      "confidence": 0.95
    }
  ],
  "guidance": "Click the OK button to dismiss error"
}
```

### Add Annotations
```http
POST /api/vision/annotate
Authorization: Bearer {token}
Content-Type: application/json

{
  "imageId": "img_123",
  "annotations": [
    {
      "type": "circle",
      "x": 100,
      "y": 200,
      "radius": 50,
      "color": "red",
      "text": "Error Here"
    }
  ]
}

Response 200:
{
  "success": true,
  "annotatedImageUrl": "/images/annotated_123.png"
}
```

---

## 👤 User Endpoints

### Get Profile
```http
GET /api/user/profile
Authorization: Bearer {token}

Response 200:
{
  "success": true,
  "user": {
    "id": "user_id",
    "email": "user@example.com",
    "name": "User Name",
    "preferences": {
      "domain": "coding",
      "level": "intermediate"
    }
  }
}
```

### Update Profile
```http
PUT /api/user/profile
Authorization: Bearer {token}
Content-Type: application/json

{
  "name": "New Name",
  "preferences": {
    "domain": "trading",
    "language": "hindi"
  }
}

Response 200:
{
  "success": true,
  "message": "Profile updated"
}
```

---

## ✅ Health Check

```http
GET /health

Response 200:
{
  "status": "healthy",
  "timestamp": "2024-01-15T10:30:00Z",
  "uptime": 3600,
  "environment": "production"
}
```

---

## 🔄 WebSocket Events

### Connect
```javascript
const socket = io('ws://localhost:3001');

socket.on('connect', () => {
  console.log('Connected');
});
```

### Guidance Stream
```javascript
socket.emit('request-guidance', {
  query: 'How to use useState?'
});

socket.on('guidance-response', (data) => {
  console.log(data.message);
});
```

### Memory Update
```javascript
socket.on('memory-updated', (data) => {
  console.log('Memory updated:', data);
});
```

---

## 📊 Error Responses

All errors follow this format:

```json
{
  "success": false,
  "status": 400,
  "message": "Descriptive error message",
  "errors": [
    {
      "field": "email",
      "message": "Invalid email format"
    }
  ]
}
```

### Common Error Codes

- `400`: Bad Request - Invalid input
- `401`: Unauthorized - Missing/invalid token
- `403`: Forbidden - Insufficient permissions
- `404`: Not Found - Resource not found
- `429`: Too Many Requests - Rate limit exceeded
- `500`: Internal Server Error

---

## 📋 Rate Limiting

- **Limit**: 100 requests per 15 minutes per IP
- **Header**: `X-RateLimit-Remaining`
- **Header**: `X-RateLimit-Reset`

---

## 🔗 Related Documentation

- [Architecture](./ARCHITECTURE.md)
- [Setup Guide](./SETUP_GUIDE.md)
- [Vision & Features](./VISION.md)
