# 🏗️ SUTRA Phase 2 - Technical Architecture & Implementation Guide

**Date**: June 3, 2026
**Type**: Enterprise AI Mentor System
**Complexity**: Advanced
**Status**: Architecture Design

---

## 🎯 System Architecture Overview

```
┌────────────────────────────────────────────────────────────────┐
│                     USER INTERFACE LAYER                        │
├─────────────────┬──────────────────┬────────────────────────────┤
│   LAPTOP (Web)  │   MOBILE (App)   │   ADMIN DASHBOARD          │
│  React + Vite  │  React Native    │   Settings & Monitoring    │
└────────┬────────┴────────┬─────────┴────────────┬───────────────┘
         │                 │                      │
         └─────────────────┼──────────────────────┘
                           │
              ┌────────────▼─────────────┐
              │   WEBSOCKET / REST API   │
              │   Socket.io Server       │
              └────────────┬─────────────┘
                           │
         ┌─────────────────┼──────────────────┐
         │                 │                  │
    ┌────▼────┐      ┌─────▼──────┐    ┌────▼──────┐
    │ Node.js │      │  Python ML │    │  Database │
    │ Express │      │  FastAPI   │    │   Layer   │
    │ Server  │      │  Service   │    │           │
    │ :3000   │      │  :5000     │    │ MongoDB   │
    │         │      │            │    │ Postgres  │
    └────┬────┘      └─────┬──────┘    │ Redis     │
         │                 │           └───────────┘
    ┌────┴─────────┬──────┴────────┐
    │              │               │
    │    Screen    │   Guidance    │   Tracking
    │   Monitor    │    Engine     │   Analytics
    │   Service    │   (LLM)       │
    │              │               │
    └──────────────┴───────────────┘
```

---

## 📡 Data Flow Diagrams

### Flow 1: Live Screen Monitoring

```
USER OPENS SETTINGS
        │
        ▼
┌──────────────────┐
│ Enable Screen    │
│ Monitoring       │
└────────┬─────────┘
         │
         ▼
┌──────────────────────────┐
│ Backend API Request      │
│ POST /screen/start       │
└────────┬────────────────┘
         │
         ▼
┌──────────────────────────┐
│ Python Service:          │
│ 1. Start OpenCV capture  │
│ 2. Get screen frames     │
│ 3. Encode to H.264      │
│ 4. Stream via RTMP/HLS  │
└────────┬────────────────┘
         │
         ▼
┌──────────────────────────┐
│ Frontend:                │
│ 1. Receive stream URL    │
│ 2. Load video player     │
│ 3. Display live video    │
│ 4. Show 30fps stream     │
└────────┬────────────────┘
         │
         ▼
┌──────────────────────────┐
│ USER SEES LIVE SCREEN    │
│ ON INTERFACE IN REAL-TIME│
└──────────────────────────┘
```

### Flow 2: Settings Update & Sync

```
USER CHANGES SETTING
(e.g., Toggle Keyboard Tracking OFF)
        │
        ▼
┌──────────────────────────┐
│ Frontend Change Event    │
│ PUT /api/settings/:id    │
│ {keyboard: false}        │
└────────┬────────────────┘
         │
         ▼
┌──────────────────────────┐
│ Backend Validates        │
│ Updates UserSettings doc │
│ in MongoDB               │
└────────┬────────────────┘
         │
         ▼
┌──────────────────────────┐
│ Emit Socket.io Event:    │
│ 'settings-updated'       │
│ To all user's devices    │
└────────┬────────────────┘
         │
         ▼
┌──────────────────────────┐
│ All Connected Devices:   │
│ Receive notification     │
│ Update local state       │
│ Disable keyboard tracking│
└────────┬────────────────┘
         │
         ▼
┌──────────────────────────┐
│ Settings Synced Across   │
│ All Devices in <100ms    │
└──────────────────────────┘
```

### Flow 3: Multi-Device Guidance Request

```
MOBILE USER CLICKS "ASK FOR HELP"
        │
        ▼
┌──────────────────────────┐
│ Mobile App sends:        │
│ POST /api/guidance/ask   │
│ with context:            │
│ - deviceId: mobile-1     │
│ - topic: "Python Error"  │
│ - screenshot (if can get)│
└────────┬────────────────┘
         │
         ▼
┌──────────────────────────┐
│ Backend receives request │
│ Checks device registry   │
│ Sees laptop-1 is primary │
└────────┬────────────────┘
         │
         ▼
┌──────────────────────────┐
│ Python AI Service:       │
│ 1. Analyze context       │
│ 2. Query Ollama LLM      │
│ 3. Generate suggestion   │
│ 4. Format response       │
└────────┬────────────────┘
         │
         ▼
┌──────────────────────────┐
│ Send Response back to    │
│ mobile-1 via WebSocket   │
└────────┬────────────────┘
         │
         ▼
┌──────────────────────────┐
│ Mobile Shows AI Guidance │
│ In real-time (~2sec)     │
└──────────────────────────┘
```

---

## 🗄️ Database Schema Design

### Collection 1: UserSettings

```javascript
db.UserSettings = {
  _id: ObjectId,
  userId: ObjectId,
  createdAt: ISODate,
  updatedAt: ISODate,
  
  // Screen monitoring
  screen: {
    monitoringEnabled: boolean,
    recordingEnabled: boolean,
    quality: "high" | "medium" | "low",
    fps: 30,
    captureInterval: 1000, // ms
    resolution: {w: 1920, h: 1080},
    maxRetention: 86400 // 24 hours in seconds
  },
  
  // Keyboard & Mouse tracking
  tracking: {
    keyboardEnabled: boolean,
    mouseEnabled: boolean,
    windowTrackingEnabled: boolean,
    activityDetectionSensitivity: "high" | "medium" | "low"
  },
  
  // AI Guidance
  guidance: {
    autoSuggestionsEnabled: boolean,
    proactiveHelpEnabled: boolean,
    errorDetectionEnabled: boolean,
    confidenceThreshold: 0.7,
    suggestionsDelay: 500, // ms
    notificationSound: boolean
  },
  
  // Devices
  devices: {
    mobileNotificationsEnabled: boolean,
    crossDeviceSyncEnabled: boolean,
    mobileGuidanceOnlyMode: boolean,
    fallbackToMobileWhenLaptopDown: boolean
  },
  
  // Privacy & Data
  privacy: {
    sessionRecordingEnabled: boolean,
    analyticsEnabled: boolean,
    chatHistoryEnabled: boolean,
    dataRetention: 90, // days
    autoDeleteOldData: boolean,
    gdprCompliant: true,
    encryptionEnabled: true
  },
  
  // Deployment
  deployment: {
    type: "cloud" | "on-premise" | "hybrid",
    region: "US-EAST" | "EU-WEST" | "APAC",
    dataLocation: "same-as-user" | "custom",
    whitelabelEnabled: boolean,
    customDomain: String || null
  }
}
```

### Collection 2: DeviceRegistry

```javascript
db.DeviceRegistry = {
  _id: ObjectId,
  userId: ObjectId,
  
  devices: [
    {
      deviceId: "laptop-win-001",
      type: "laptop" | "mobile" | "tablet",
      platform: "windows" | "linux" | "macos" | "ios" | "android",
      name: "Work Laptop",
      isPrimary: true,
      
      // Connection info
      ipAddress: "192.168.1.100",
      lastSeen: ISODate,
      status: "online" | "offline" | "idle",
      
      // Device capabilities
      capabilities: {
        screenCapture: true,
        keyboardTracking: true,
        mouseTracking: true,
        videoStreaming: true,
        offlineMode: false
      },
      
      // Sync info
      lastSyncTime: ISODate,
      pendingSyncItems: 0,
      syncStatus: "synced" | "syncing" | "pending",
      
      // Settings override (per-device)
      settingsOverride: {
        screenMonitoring: true,
        trackingEnabled: true
      }
    }
  ]
}
```

### Collection 3: ScreenCaptures

```javascript
db.ScreenCaptures = {
  _id: ObjectId,
  userId: ObjectId,
  deviceId: "laptop-win-001",
  
  // Frame info
  frameNumber: 1234,
  timestamp: ISODate,
  duration: 33, // ms (1000/30fps)
  
  // Capture details
  resolution: {w: 1920, h: 1080},
  fps: 30,
  quality: "high",
  
  // Storage
  videoSegmentUrl: "s3://sutra-videos/...",
  thumbnailUrl: "s3://sutra-thumbs/...",
  storageSize: 2048000, // bytes
  
  // Metadata
  metadata: {
    activeApplication: "Visual Studio Code",
    windowTitle: "index.js",
    colorDepth: 32,
    refreshRate: 60
  },
  
  // Expiration
  expiresAt: ISODate, // TTL index
  retentionDays: 1
}
```

### Collection 4: GuidanceLogs

```javascript
db.GuidanceLogs = {
  _id: ObjectId,
  userId: ObjectId,
  requestingDeviceId: "mobile-1",
  
  // Request details
  requestType: "auto" | "manual",
  timestamp: ISODate,
  topic: "Python Error",
  context: String,
  
  // AI Response
  aiModel: "llama2",
  confidence: 0.87,
  responseTime: 2341, // ms
  suggestion: String,
  
  // User feedback
  userFeedback: {
    helpful: true | false,
    rating: 1-5,
    timestamp: ISODate
  },
  
  // Tracking
  sessionId: ObjectId,
  relatedScreenCapture: ObjectId || null,
  followUp: {
    asked: boolean,
    timestamp: ISODate || null
  }
}
```

### Collection 5: SessionLogs

```javascript
db.SessionLogs = {
  _id: ObjectId,
  userId: ObjectId,
  
  // Session info
  sessionStartTime: ISODate,
  sessionEndTime: ISODate || null,
  duration: 3600000, // ms
  status: "active" | "completed" | "interrupted",
  
  // Devices involved
  devicesInSession: ["laptop-1", "mobile-1"],
  primaryDevice: "laptop-1",
  
  // Activity summary
  activity: {
    screenCapturesCount: 1800, // 30fps for 1 hour
    keyboardEventsCount: 450,
    mouseEventsCount: 2300,
    guidanceRequestsCount: 8,
    errorsDetected: 3
  },
  
  // Guidance summary
  guidance: {
    suggestionsGiven: 12,
    averageResponseTime: 1200, // ms
    userRating: 4.5
  },
  
  // Data stored
  totalDataSize: 52428800, // bytes (50MB)
  
  // Privacy
  encrypted: true,
  automaticallyDeleted: false
}
```

---

## 🔌 API Endpoints (Complete Specification)

### Settings API

```javascript
// Get all settings
GET /api/settings/:userId
Response: { success, settings }

// Update full settings
POST /api/settings/:userId
Body: { settings: {...} }
Response: { success, updatedSettings }

// Update specific setting
PATCH /api/settings/:userId/:category/:key
Body: { value: ... }
Response: { success, updated }

// Bulk update
PUT /api/settings/:userId/bulk
Body: { 
  updates: [
    { path: "screen.monitoringEnabled", value: true },
    { path: "tracking.keyboardEnabled", value: false }
  ]
}
Response: { success, applied }

// Clear specific data
DELETE /api/settings/:userId/data/:type
Response: { success, deletedCount }

// Reset to defaults
POST /api/settings/:userId/reset
Response: { success, resetSettings }
```

### Screen Monitoring API

```javascript
// Start monitoring
POST /api/screen/start
Body: { deviceId, quality: "high" }
Response: { success, streamUrl, streamId }

// Stop monitoring
POST /api/screen/stop
Body: { deviceId, streamId }
Response: { success, stopped }

// Get live stream
GET /api/screen/stream/:streamId
Response: RTMP/HLS stream

// Get latest frame
GET /api/screen/latest-frame/:deviceId
Response: { frameUrl, timestamp, resolution }

// Get frame history
GET /api/screen/history/:deviceId?limit=10&skip=0
Response: { frames: [...], total }

// Analyze current screen
POST /api/screen/analyze
Body: { deviceId }
Response: { analysis, suggestions }
```

### Device Sync API

```javascript
// Register device
POST /api/devices/register
Body: {
  type: "laptop",
  platform: "windows",
  name: "My Laptop",
  capabilities: {...}
}
Response: { success, deviceId }

// List user's devices
GET /api/devices/list
Response: { devices: [...], count }

// Get device status
GET /api/devices/:deviceId/status
Response: { status, lastSeen, syncStatus }

// Sync device settings
POST /api/devices/:deviceId/sync
Response: { success, synced, settings }

// Unregister device
DELETE /api/devices/:deviceId
Response: { success, unregistered }

// Update device settings
PUT /api/devices/:deviceId/settings
Body: { settings: {...} }
Response: { success, updated }
```

### Guidance API

```javascript
// Request guidance
POST /api/guidance/request
Body: {
  topic: String,
  context: String,
  requestingDevice: String
}
Response: { success, suggestion, confidence }

// Get guidance history
GET /api/guidance/history?limit=20
Response: { history: [...], total }

// Rate guidance
POST /api/guidance/:guidanceId/rate
Body: { rating: 1-5, helpful: boolean }
Response: { success, recorded }

// Get suggestions for current context
GET /api/guidance/suggestions/:deviceId
Response: { suggestions: [...] }

// Manual guidance request
POST /api/guidance/manual-help
Body: { deviceId, description }
Response: { guidance: String }
```

### Analytics API

```javascript
// Get session analytics
GET /api/analytics/sessions?days=7
Response: { sessions: [...], stats }

// Get device usage
GET /api/analytics/devices?period=month
Response: { devices: [...], usage }

// Get guidance effectiveness
GET /api/analytics/guidance?metric=helpfulness
Response: { metric: String, data: [...] }

// Export data
POST /api/analytics/export
Body: { format: "csv" | "json", dateRange }
Response: download link
```

---

## 🔐 Security Architecture

### Authentication Flow

```
┌─────────────────┐
│  User Login     │
└────────┬────────┘
         │
         ▼
┌─────────────────────────┐
│ Validate credentials    │
│ Check password hash     │
└────────┬────────────────┘
         │
         ▼
┌─────────────────────────┐
│ Generate JWT token      │
│ with RSA-2048 signature │
└────────┬────────────────┘
         │
         ▼
┌─────────────────────────┐
│ Return JWT + Refresh    │
│ token in HTTP-only      │
│ secure cookie           │
└────────┬────────────────┘
         │
         ▼
┌─────────────────────────┐
│ Client stores tokens    │
│ Sends JWT in headers    │
│ for API requests        │
└────────┬────────────────┘
         │
         ▼
┌─────────────────────────┐
│ Server validates JWT    │
│ Checks expiration       │
│ Allows/denies request   │
└─────────────────────────┘
```

### Encryption Strategy

```
Data at Rest:
├─ MongoDB: AES-256 encryption
├─ Redis: TLS encrypted connections
├─ S3 uploads: AES-256 encryption
└─ Local files: AES-256

Data in Transit:
├─ API calls: TLS 1.3
├─ WebSocket: WSS (secure)
├─ Video stream: Encrypted H.264
└─ Device sync: End-to-end

Keys Management:
├─ Master key: AWS KMS
├─ Data keys: Rotated monthly
├─ API keys: Hashed with bcrypt
└─ Secrets: Environment variables
```

---

## 📊 Performance Specifications

```
Target Metrics:
├─ API Response Time: < 100ms (p95)
├─ Screen Stream Latency: < 1 second
├─ Device Sync: < 500ms
├─ Guidance Generation: < 2 seconds
├─ Mobile Notification: < 100ms
├─ UI Load Time: < 1 second
├─ Screen Recording Quality: 30fps @ 1080p
└─ Concurrent Users per Instance: 100+

Infrastructure:
├─ Horizontal scaling via load balancer
├─ Database read replicas
├─ Redis cluster for caching
├─ CDN for static assets
├─ Video stream edge servers
└─ Auto-scaling groups for Python service
```

---

## 🚀 Deployment Orchestration

### Docker Services (Updated)

```yaml
services:
  # Existing
  mongodb, postgresql, redis, backend, 
  python-service, ollama, frontend, nginx
  
  # NEW SERVICES
  screen-capture:
    image: sutra/screen-capture:latest
    environment: CAPTURE_QUALITY=high
    volumes: ['/dev/dri:/dev/dri']  # GPU access
    network_mode: host              # For screen capture
    
  video-encoder:
    image: sutra/video-encoder:latest
    depends_on: [screen-capture]
    environment: ENCODER_THREADS=4
    
  device-sync:
    image: sutra/device-sync:latest
    depends_on: [redis, mongodb]
    
  guidance-engine:
    image: sutra/guidance-ai:latest
    depends_on: [python-service, ollama]
    environment: LLM_MODEL=llama2
    
  mobile-api:
    image: sutra/mobile-api:latest
    depends_on: [backend, redis]
    ports: ["3001:3001"]
```

---

## 📱 Mobile App Stack

```
React Native
├─ Screens
│  ├─ HomeScreen (Dashboard)
│  ├─ GuidanceScreen (AI Help)
│  ├─ DeviceStatusScreen (Sync info)
│  ├─ SettingsScreen
│  └─ HistoryScreen
│
├─ Components
│  ├─ NotificationBadge
│  ├─ GuidanceCard
│  ├─ DeviceIndicator
│  └─ StreamPlayer
│
├─ State Management
│  └─ Redux Toolkit
│
├─ Networking
│  └─ Socket.io Client
│  └─ Axios for REST
│
├─ Storage
│  └─ AsyncStorage (local cache)
│  └─ SQLite (offline data)
│
└─ Push Notifications
   └─ Firebase Cloud Messaging (FCM)
```

---

## 🎯 Next Steps

```
1. Create all backend routes
2. Build Python services
3. Design React components
4. Implement database models
5. Setup Docker services
6. Create mobile app
7. Test multi-device sync
8. Deploy to staging
9. Performance testing
10. Customer onboarding
```

---

**Ready to start implementation!** 🚀

