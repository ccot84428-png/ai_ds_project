# 🏗️ SUTRA Vision Agent - Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         Frontend Layer                          │
│  ┌──────────────┬──────────────┬──────────────┬──────────────┐  │
│  │  Dashboard   │   Coding     │   Trading    │  Learning    │  │
│  │              │   Studio     │   Room       │  Center      │  │
│  └──────────────┴──────────────┴──────────────┴──────────────┘  │
│                    React 18 + TailwindCSS                       │
└─────────────────────────────────────────────────────────────────┘
                              ↓ (HTTP/WebSocket)
┌─────────────────────────────────────────────────────────────────┐
│                      API Gateway Layer                          │
│  (Express.js) → Rate Limiting → CORS → Authentication          │
└─────────────────────────────────────────────────────────────────┘
         ↓                              ↓                   ↓
    ┌────────────┐              ┌──────────────┐    ┌────────────┐
    │  Node.js   │              │  FastAPI     │    │  WebSocket │
    │  Backend   │              │  Python      │    │   Server   │
    │ (Express)  │              │  Service     │    │ (Socket.io)│
    └────────────┘              └──────────────┘    └────────────┘
         ↓                             ↓
    ┌────────────┐              ┌──────────────┐
    │ Auth Logic │              │  Computer    │
    │ Guidance   │              │  Vision      │
    │ API Routes │              │  ML Models   │
    └────────────┘              └──────────────┘
         ↓                             ↓
┌─────────────────────────────────────────────────────────────────┐
│                         Data Layer                              │
│  ┌─────────────┬─────────────┬────────────┬──────────────────┐  │
│  │  MongoDB    │ PostgreSQL  │   Redis    │   Vector DB      │  │
│  │  (Primary)  │ (Analytics) │ (Cache)    │  (Embeddings)    │  │
│  └─────────────┴─────────────┴────────────┴──────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
         ↓                      ↓               ↓
    ┌────────────┐         ┌────────────┐  ┌──────────────┐
    │   Ollama   │         │  External  │  │    Cache     │
    │   (LLM)    │         │   APIs     │  │    Layer     │
    └────────────┘         └────────────┘  └──────────────┘
```

---

## 📁 Component Breakdown

### Frontend (React)
- **Dashboard**: Overview and navigation
- **Coding Studio**: Live screen monitoring, error highlighting, code guidance
- **Trading Room**: Market analysis, signals, risk management
- **Learning Center**: Interactive learning with AI assistance

### Backend (Node.js)
- **Auth Service**: JWT-based authentication
- **Guidance Engine**: Request processing and response generation
- **Memory Manager**: User preferences and learning history
- **Trade Manager**: Trading signals and market data
- **Vision Coordinator**: Coordinates with Python service

### Python Service (FastAPI)
- **Vision Module**: Screen capture, object detection, annotation
- **LLM Integration**: Local Ollama + external APIs
- **Trading Analysis**: Technical analysis, indicators
- **Memory Embeddings**: Vector database operations

### Databases
- **MongoDB**: User profiles, guidance logs, trading history
- **PostgreSQL**: Analytics, detailed logging
- **Redis**: Session cache, real-time data
- **Vector DB**: Embeddings for memory similarity

---

## 🔄 Data Flow

### 1. Guidance Request Flow
```
User Query → Frontend → Node Backend → LLM (Ollama/OpenAI) → Response
                ↓
            Memory System (Store learning patterns)
```

### 2. Screen Monitoring Flow
```
User Screen → Python Service → Vision Analysis → Annotations → Frontend Overlay
```

### 3. Trading Analysis Flow
```
Market Data → Python Service → Technical Analysis → Signals → UI
```

---

## 🔐 Security

- **JWT Authentication**: Secure token-based auth
- **CORS Policy**: Restricted origins
- **Rate Limiting**: 100 requests per 15 minutes
- **Input Validation**: Joi schema validation
- **Database Encryption**: Encrypted sensitive data
- **HTTPS/TLS**: In production

---

## 📊 Performance Considerations

1. **Caching**: Redis for frequently accessed data
2. **Load Balancing**: Nginx reverse proxy
3. **Database Indexing**: Optimized queries
4. **Vector DB**: Efficient similarity search
5. **Model Optimization**: Quantized models for faster inference

---

## 🚀 Deployment

- **Docker Containerization**: Each service in its own container
- **Docker Compose**: Local development orchestration
- **Kubernetes**: Production orchestration (future)
- **CI/CD**: GitHub Actions for automated testing and deployment

---

## 📝 Environment Variables

See [.env.example](.env.example) for all configuration options.

---

## 🔗 Related Documentation

- [API Documentation](./API_DOCS.md)
- [Setup Guide](./SETUP_GUIDE.md)
- [Vision & Features](./VISION.md)
