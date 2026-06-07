# 💾 SUTRA Vision Agent - Database Schema

## Collections/Tables Overview

### 1. Users Collection (MongoDB)
```javascript
{
  _id: ObjectId,
  email: String (unique, required),
  passwordHash: String (bcrypted),
  name: String,
  avatar: String (URL),
  language: String,
  domain: String (coding/trading/learning),
  level: String (beginner/intermediate/advanced),
  createdAt: Date,
  updatedAt: Date,
  isActive: Boolean,
  preferences: {
    theme: String,
    notifications: Boolean,
    language: String,
    aiSpeed: String (slow/normal/fast),
    aiTone: String (formal/casual/very-casual)
  },
  stats: {
    guidanceSessions: Number,
    tradingSignals: Number,
    memoryEntries: Number,
    successRate: Number
  }
}
```

### 2. Guidance Logs (MongoDB)
```javascript
{
  _id: ObjectId,
  userId: ObjectId (ref: Users),
  query: String,
  response: String,
  domain: String,
  duration: Number (ms),
  helpful: Boolean,
  feedback: String,
  timestamp: Date,
  steps: [
    {
      number: Number,
      instruction: String,
      code: String,
      tips: [String]
    }
  ]
}
```

### 3. Memory Entries (MongoDB)
```javascript
{
  _id: ObjectId,
  userId: ObjectId (ref: Users),
  type: String (learning/preference/mistake/success),
  content: String,
  embedding: [Number] (vector embedding),
  tags: [String],
  importance: Number (1-10),
  expiresAt: Date,
  createdAt: Date,
  lastAccessed: Date
}
```

### 4. Trading Signals (MongoDB)
```javascript
{
  _id: ObjectId,
  userId: ObjectId (ref: Users),
  symbol: String,
  signalType: String (BUY/SELL/HOLD),
  entryPrice: Number,
  stopLoss: Number,
  target: Number,
  confidence: Number (0-1),
  indicators: {
    rsi: Number,
    macd: String,
    sma: String,
    ema: String
  },
  status: String (active/closed/cancelled),
  pnl: Number,
  createdAt: Date,
  closedAt: Date
}
```

### 5. Screen Monitoring (MongoDB)
```javascript
{
  _id: ObjectId,
  userId: ObjectId (ref: Users),
  screenshot: String (URL),
  detections: [
    {
      object: String,
      location: { x: Number, y: Number, width: Number, height: Number },
      confidence: Number,
      action: String
    }
  ],
  annotations: String (URL),
  guidance: String,
  timestamp: Date
}
```

### 6. Analytics Table (PostgreSQL)
```sql
CREATE TABLE analytics (
  id SERIAL PRIMARY KEY,
  user_id UUID NOT NULL REFERENCES users(id),
  event_type VARCHAR(50),
  domain VARCHAR(50),
  duration_ms INTEGER,
  success BOOLEAN,
  metadata JSONB,
  created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_user_analytics ON analytics(user_id, created_at);
```

### 7. Sessions Table (PostgreSQL/Redis)
```sql
CREATE TABLE sessions (
  session_id VARCHAR(255) PRIMARY KEY,
  user_id UUID NOT NULL REFERENCES users(id),
  token VARCHAR(500) NOT NULL,
  expires_at TIMESTAMP NOT NULL,
  created_at TIMESTAMP DEFAULT NOW(),
  device VARCHAR(100),
  ip_address VARCHAR(45)
);
```

### 8. Vector Database Schema
```
Table: memory_vectors
{
  id: UUID (Primary Key),
  user_id: UUID (Index),
  text: String,
  embedding: VECTOR(384),  -- Using all-MiniLM-L6-v2
  type: String,
  metadata: JSONB,
  similarity_index: HNSW,  -- For fast similarity search
  created_at: Timestamp,
  updated_at: Timestamp
}
```

---

## Indexes & Performance

### MongoDB Indexes
```javascript
// Users
db.users.createIndex({ email: 1 }, { unique: true })
db.users.createIndex({ createdAt: -1 })

// Guidance Logs
db.guidance_logs.createIndex({ userId: 1, createdAt: -1 })
db.guidance_logs.createIndex({ domain: 1 })

// Memory
db.memory.createIndex({ userId: 1, importance: -1 })
db.memory.createIndex({ embedding: "2dsphere" })

// Trading
db.trading_signals.createIndex({ userId: 1, symbol: 1 })
db.trading_signals.createIndex({ createdAt: -1 })
```

### PostgreSQL Indexes
```sql
CREATE INDEX idx_user_email ON users(email);
CREATE INDEX idx_analytics_timestamp ON analytics(created_at DESC);
CREATE INDEX idx_sessions_user_id ON sessions(user_id);
CREATE INDEX idx_sessions_expires ON sessions(expires_at);
```

---

## Data Retention & Cleanup

```javascript
// Auto-delete old memory entries
db.memory.deleteMany({
  expiresAt: { $lt: new Date() }
})

// Archive old guidance logs
db.guidance_logs.deleteMany({
  createdAt: { $lt: new Date(Date.now() - 90*24*60*60*1000) }
})

// Clean expired sessions
DELETE FROM sessions WHERE expires_at < NOW();
```

---

## Relationships

```
User (1) ─────→ (M) Guidance Logs
  │             (M) Memory Entries
  │             (M) Trading Signals
  │             (M) Screen Monitoring
  │             (M) Sessions
  └─────────────(M) Analytics Events
```

---

## Related Documentation

- [Architecture](./ARCHITECTURE.md)
- [API Documentation](./API_DOCS.md)
- [Setup Guide](./SETUP_GUIDE.md)
