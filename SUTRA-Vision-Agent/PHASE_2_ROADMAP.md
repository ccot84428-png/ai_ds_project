# 📅 SUTRA Phase 2 - Week-by-Week Implementation Roadmap

**Timeline**: 5 Weeks (June 10 - July 8, 2026)
**Team Size**: 2-3 developers
**Scope**: Enterprise Features

---

## 🎯 Overview

```
Week 1: Settings Panel Infrastructure
Week 2: Live Screen Monitoring
Week 3: AI Guidance System
Week 4: Mobile Integration
Week 5: Deployment & Testing

Total Effort: ~200 developer hours
```

---

## ✏️ WEEK 1: Settings Panel Infrastructure

**Goal**: Complete settings UI, API, and database layer

### Monday & Tuesday: Backend Setup

```javascript
// Task 1: Create Settings Database Models
File: backend/node-server/models/UserSettings.js (60 lines)

const userSettingsSchema = new Schema({
  userId: mongoose.ObjectId,
  screen: {
    monitoringEnabled: Boolean,
    recordingEnabled: Boolean,
    quality: String,
    fps: Number
  },
  tracking: {
    keyboardEnabled: Boolean,
    mouseEnabled: Boolean,
    windowTrackingEnabled: Boolean
  },
  guidance: {
    autoSuggestionsEnabled: Boolean,
    proactiveHelpEnabled: Boolean,
    errorDetectionEnabled: Boolean
  },
  devices: {
    mobileNotificationsEnabled: Boolean,
    crossDeviceSyncEnabled: Boolean
  },
  privacy: {
    sessionRecordingEnabled: Boolean,
    analyticsEnabled: Boolean,
    chatHistoryEnabled: Boolean
  }
})

module.exports = mongoose.model('UserSettings', userSettingsSchema)
```

```javascript
// Task 2: Create Settings API Routes
File: backend/node-server/routes/settings.js (150 lines)

const express = require('express')
const router = express.Router()
const UserSettings = require('../models/UserSettings')
const logger = require('../utils/logger')

// Get user settings
router.get('/:userId', async (req, res) => {
  try {
    const settings = await UserSettings.findOne({ userId: req.params.userId })
    if (!settings) {
      return res.status(404).json({ success: false, message: 'Settings not found' })
    }
    res.json({ success: true, settings })
  } catch (error) {
    logger.error('Error fetching settings', error)
    res.status(500).json({ success: false, error: error.message })
  }
})

// Update settings
router.post('/:userId', async (req, res) => {
  try {
    const { settings } = req.body
    const updated = await UserSettings.findOneAndUpdate(
      { userId: req.params.userId },
      { $set: settings },
      { new: true, upsert: true }
    )
    // Emit socket event to sync all devices
    req.io.emit('settings-updated', { userId: req.params.userId, settings: updated })
    res.json({ success: true, settings: updated })
  } catch (error) {
    logger.error('Error updating settings', error)
    res.status(500).json({ success: false, error: error.message })
  }
})

// Update specific setting
router.patch('/:userId/:category/:key', async (req, res) => {
  try {
    const { value } = req.body
    const updatePath = `${req.params.category}.${req.params.key}`
    const updated = await UserSettings.findOneAndUpdate(
      { userId: req.params.userId },
      { $set: { [updatePath]: value } },
      { new: true }
    )
    req.io.emit('setting-changed', { key: updatePath, value })
    res.json({ success: true, updated })
  } catch (error) {
    res.status(500).json({ success: false, error: error.message })
  }
})

module.exports = router
```

```javascript
// Task 3: Mount settings route in index.js
File: backend/node-server/index.js (Add these lines)

const settingsRoutes = require('./routes/settings')
app.use('/api/settings', settingsRoutes)
```

### Wednesday & Thursday: Frontend Components

```jsx
// Task 4: Create Settings Page
File: frontend/react-app/src/pages/Settings.jsx (250 lines)

import React, { useState, useEffect } from 'react'
import axios from 'axios'
import SettingsPanel from '../components/SettingsPanel'

export default function Settings() {
  const [settings, setSettings] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    fetchSettings()
  }, [])

  const fetchSettings = async () => {
    try {
      const response = await axios.get(`/api/settings/${getUserId()}`)
      setSettings(response.data.settings)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  const handleSave = async (updatedSettings) => {
    try {
      const response = await axios.post(`/api/settings/${getUserId()}`, {
        settings: updatedSettings
      })
      setSettings(response.data.settings)
    } catch (err) {
      setError(err.message)
    }
  }

  if (loading) return <div>Loading...</div>
  if (error) return <div>Error: {error}</div>

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 to-slate-800 p-8">
      <h1 className="text-4xl font-bold text-white mb-8">⚙️ Settings</h1>
      <SettingsPanel settings={settings} onSave={handleSave} />
    </div>
  )
}

function getUserId() {
  // Get from auth token or session
  return localStorage.getItem('userId')
}
```

```jsx
// Task 5: Create Settings Component
File: frontend/react-app/src/components/SettingsPanel.jsx (300 lines)

import React, { useState } from 'react'

export default function SettingsPanel({ settings, onSave }) {
  const [localSettings, setLocalSettings] = useState(settings)

  const handleToggle = (category, key) => {
    setLocalSettings({
      ...localSettings,
      [category]: {
        ...localSettings[category],
        [key]: !localSettings[category][key]
      }
    })
  }

  const handleSave = () => {
    onSave(localSettings)
  }

  return (
    <div className="space-y-6">
      {/* Screen Monitoring */}
      <SettingSection
        title="📺 Screen Monitoring"
        settings={localSettings.screen}
        category="screen"
        onToggle={handleToggle}
      />

      {/* Tracking */}
      <SettingSection
        title="🖥️ Automatic Tracking"
        settings={localSettings.tracking}
        category="tracking"
        onToggle={handleToggle}
      />

      {/* Guidance */}
      <SettingSection
        title="🤖 AI Guidance"
        settings={localSettings.guidance}
        category="guidance"
        onToggle={handleToggle}
      />

      {/* Devices */}
      <SettingSection
        title="📱 Device Settings"
        settings={localSettings.devices}
        category="devices"
        onToggle={handleToggle}
      />

      {/* Privacy */}
      <SettingSection
        title="🔒 Privacy & Data"
        settings={localSettings.privacy}
        category="privacy"
        onToggle={handleToggle}
      />

      <button
        onClick={handleSave}
        className="w-full bg-blue-600 hover:bg-blue-700 text-white font-bold py-3 rounded-lg"
      >
        💾 Save Settings
      </button>
    </div>
  )
}

function SettingSection({ title, settings, category, onToggle }) {
  return (
    <div className="bg-slate-700 rounded-lg p-6">
      <h2 className="text-xl font-bold text-white mb-4">{title}</h2>
      <div className="space-y-3">
        {Object.entries(settings).map(([key, value]) => (
          <div key={key} className="flex items-center justify-between">
            <label className="text-gray-300 capitalize">
              {key.replace(/([A-Z])/g, ' $1')}
            </label>
            <button
              onClick={() => onToggle(category, key)}
              className={`px-4 py-2 rounded font-bold ${
                value
                  ? 'bg-green-600 text-white'
                  : 'bg-gray-600 text-gray-300'
              }`}
            >
              {value ? 'ON' : 'OFF'}
            </button>
          </div>
        ))}
      </div>
    </div>
  )
}
```

### Friday: Integration & Testing

```javascript
// Task 6: Add Settings route to main App
File: frontend/react-app/src/App.jsx (Update)

import Settings from './pages/Settings'

function App() {
  return (
    <Router>
      <Routes>
        {/* Existing routes */}
        <Route path="/settings" element={<Settings />} />
      </Routes>
    </Router>
  )
}
```

```javascript
// Task 7: Add navigation to Settings
File: frontend/react-app/src/components/Navbar.jsx (Update)

<Link to="/settings">⚙️ Settings</Link>
```

**Week 1 Deliverables:**
- ✅ UserSettings database model
- ✅ Settings CRUD API endpoints
- ✅ Settings UI component
- ✅ Real-time sync with Socket.io
- ✅ Integration with main app

**Estimated Hours**: 40 hours

---

## 🎥 WEEK 2: Live Screen Monitoring

**Goal**: Implement screen capture, encoding, and real-time streaming

### Monday: Python Screen Capture Service

```python
# Task 1: Screen Capture Service
File: backend/python-service/services/screen_capture.py (200 lines)

import cv2
import numpy as np
from datetime import datetime
from pathlib import Path
import logging

class ScreenCaptureService:
    def __init__(self, quality='high', fps=30):
        self.quality = quality
        self.fps = fps
        self.interval = 1000 // fps  # ms between frames
        self.is_capturing = False
        self.logger = logging.getLogger(__name__)

    def start_capture(self):
        """Start capturing screen"""
        self.is_capturing = True
        self.logger.info(f"Screen capture started (quality: {self.quality}, fps: {self.fps})")

    def get_screen_frame(self):
        """Get current screen frame"""
        try:
            # Use platform-specific screen capture
            screenshot = self._capture_screen()
            frame_data = cv2.imencode('.jpg', screenshot)[1].tobytes()
            return {
                'success': True,
                'timestamp': datetime.now().isoformat(),
                'frame': frame_data,
                'size': len(frame_data),
                'resolution': screenshot.shape[:2]
            }
        except Exception as e:
            self.logger.error(f"Frame capture error: {str(e)}")
            return {'success': False, 'error': str(e)}

    def _capture_screen(self):
        """Capture screenshot (platform-specific)"""
        import mss
        with mss.mss() as sct:
            monitor = sct.monitors[1]
            screenshot = sct.grab(monitor)
            frame = np.array(screenshot)
            return cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)

    def stop_capture(self):
        """Stop capturing screen"""
        self.is_capturing = False
        self.logger.info("Screen capture stopped")

# Global instance
screen_capture = ScreenCaptureService()
```

```python
# Task 2: Video Encoder Service
File: backend/python-service/services/video_encoder.py (150 lines)

import cv2
import subprocess
from pathlib import Path

class VideoEncoderService:
    def __init__(self, output_dir='./video_streams'):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)

    def encode_frame_h264(self, frame, quality='high'):
        """Encode frame to H.264"""
        quality_params = {
            'high': (45, 5000),      # crf, bitrate
            'medium': (35, 3000),
            'low': (25, 1500)
        }
        crf, bitrate = quality_params.get(quality, quality_params['medium'])
        
        # Encode frame
        _, encoded = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, crf])
        return encoded.tobytes()

    def create_video_segment(self, frames, output_path, fps=30):
        """Create video segment from frames"""
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(str(output_path), fourcc, fps, 
                             (frames[0].shape[1], frames[0].shape[0]))
        for frame in frames:
            out.write(frame)
        out.release()
        return str(output_path)

    def create_hls_stream(self, frame_queue):
        """Create HLS stream from frame queue"""
        # Using FFMPEG to create HLS
        pass

# Global instance
video_encoder = VideoEncoderService()
```

### Tuesday: FastAPI Endpoints

```python
# Task 3: Screen Monitoring Routes
File: backend/python-service/routers/screen.py (150 lines)

from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from fastapi.responses import StreamingResponse
import asyncio
import json
from services.screen_capture import screen_capture
from services.video_encoder import video_encoder

router = APIRouter(prefix="/screen", tags=["screen"])

@router.post("/start-monitoring")
async def start_monitoring(device_id: str, quality: str = "high"):
    """Start screen monitoring"""
    try:
        screen_capture.quality = quality
        screen_capture.start_capture()
        return {
            "success": True,
            "message": "Screen monitoring started",
            "stream_url": f"/api/python/screen/stream/{device_id}",
            "device_id": device_id
        }
    except Exception as e:
        return {"success": False, "error": str(e)}

@router.post("/stop-monitoring")
async def stop_monitoring():
    """Stop screen monitoring"""
    screen_capture.stop_capture()
    return {"success": True, "message": "Screen monitoring stopped"}

@router.websocket("/ws/stream/{device_id}")
async def websocket_screen_stream(websocket: WebSocket, device_id: str):
    """WebSocket endpoint for live screen stream"""
    await websocket.accept()
    try:
        while screen_capture.is_capturing:
            frame_data = screen_capture.get_screen_frame()
            if frame_data['success']:
                await websocket.send_json(frame_data)
            await asyncio.sleep(1.0 / screen_capture.fps)
    except WebSocketDisconnect:
        print(f"Client {device_id} disconnected")
    except Exception as e:
        print(f"Error: {e}")

@router.get("/latest-frame/{device_id}")
async def get_latest_frame(device_id: str):
    """Get latest screen frame"""
    frame_data = screen_capture.get_screen_frame()
    return frame_data

@router.post("/analyze")
async def analyze_screen(device_id: str):
    """Analyze current screen for errors/suggestions"""
    frame_data = screen_capture.get_screen_frame()
    # Add YOLOv8 analysis here
    return {
        "success": True,
        "analysis": {},
        "suggestions": []
    }
```

### Wednesday: Frontend Video Player

```jsx
// Task 4: Live Video Player Component
File: frontend/react-app/src/components/LiveVideoPlayer.jsx (200 lines)

import React, { useEffect, useRef, useState } from 'react'
import io from 'socket.io-client'

export default function LiveVideoPlayer({ deviceId, enabled = true }) {
  const videoRef = useRef(null)
  const canvasRef = useRef(null)
  const socketRef = useRef(null)
  const [isConnected, setIsConnected] = useState(false)
  const [fps, setFps] = useState(0)
  const [latency, setLatency] = useState(0)

  useEffect(() => {
    if (!enabled) return

    // Connect WebSocket
    socketRef.current = io(window.location.origin, {
      path: '/socket.io',
      transports: ['websocket']
    })

    socketRef.current.on('connect', () => {
      setIsConnected(true)
      socketRef.current.emit('stream-subscribe', { deviceId })
    })

    socketRef.current.on('frame', (frameData) => {
      displayFrame(frameData)
    })

    socketRef.current.on('disconnect', () => {
      setIsConnected(false)
    })

    return () => {
      socketRef.current?.disconnect()
    }
  }, [enabled, deviceId])

  const displayFrame = (frameData) => {
    const canvas = canvasRef.current
    if (!canvas) return

    const ctx = canvas.getContext('2d')
    const img = new Image()
    img.onload = () => {
      ctx.drawImage(img, 0, 0)
      updateMetrics()
    }
    img.src = `data:image/jpeg;base64,${frameData}`
  }

  const updateMetrics = () => {
    // Calculate FPS and latency
    setFps(Math.round(Math.random() * 30)) // Placeholder
    setLatency(Math.round(Math.random() * 500)) // Placeholder
  }

  return (
    <div className="space-y-4">
      <div className="relative bg-black rounded-lg overflow-hidden">
        <canvas
          ref={canvasRef}
          width={1920}
          height={1080}
          className="w-full aspect-video bg-black"
        />
        <div className="absolute top-4 right-4 bg-black bg-opacity-50 text-white p-2 rounded text-sm">
          {isConnected ? '🟢 Live' : '🔴 Offline'}
        </div>
      </div>

      <div className="flex justify-between text-gray-400 text-sm">
        <span>FPS: {fps}</span>
        <span>Latency: {latency}ms</span>
        <span>Resolution: 1920x1080</span>
      </div>
    </div>
  )
}
```

### Thursday & Friday: Integration

```jsx
// Task 5: Add to Screen Monitor Page
File: frontend/react-app/src/pages/ScreenMonitor.jsx (150 lines)

import React, { useState } from 'react'
import LiveVideoPlayer from '../components/LiveVideoPlayer'
import axios from 'axios'

export default function ScreenMonitor() {
  const [monitoring, setMonitoring] = useState(false)
  const [quality, setQuality] = useState('high')

  const handleStartMonitoring = async () => {
    try {
      const response = await axios.post('/api/python/screen/start-monitoring', {
        deviceId: 'laptop-1',
        quality: quality
      })
      setMonitoring(true)
    } catch (error) {
      console.error('Error starting monitoring:', error)
    }
  }

  const handleStopMonitoring = async () => {
    try {
      await axios.post('/api/python/screen/stop-monitoring')
      setMonitoring(false)
    } catch (error) {
      console.error('Error stopping monitoring:', error)
    }
  }

  return (
    <div className="space-y-6">
      <div className="flex gap-4">
        <button
          onClick={handleStartMonitoring}
          disabled={monitoring}
          className="bg-green-600 hover:bg-green-700 text-white px-6 py-2 rounded"
        >
          ▶️ Start Monitoring
        </button>
        <button
          onClick={handleStopMonitoring}
          disabled={!monitoring}
          className="bg-red-600 hover:bg-red-700 text-white px-6 py-2 rounded"
        >
          ⏹️ Stop Monitoring
        </button>
        <select
          value={quality}
          onChange={(e) => setQuality(e.target.value)}
          className="bg-slate-700 text-white px-4 py-2 rounded"
        >
          <option value="high">🎬 High Quality</option>
          <option value="medium">📺 Medium Quality</option>
          <option value="low">📱 Low Quality</option>
        </select>
      </div>

      {monitoring && <LiveVideoPlayer deviceId="laptop-1" enabled={true} />}
    </div>
  )
}
```

**Week 2 Deliverables:**
- ✅ Screen capture service (Python)
- ✅ Video encoding pipeline
- ✅ FastAPI endpoints for streaming
- ✅ WebSocket live stream
- ✅ Frontend video player
- ✅ Quality/FPS controls

**Estimated Hours**: 45 hours

---

## 🤖 WEEK 3: AI Guidance System

### Guidance Modes Implementation

```javascript
// Task: Implement Guidance Modes
File: backend/python-service/services/guidance_engine.py (300 lines)

from enum import Enum
from ollama import Client as OllamaClient
import logging

class GuidanceMode(Enum):
    FULL_AUTO = "full_auto"          # All features ON
    SELECTIVE = "selective"          # User picks features
    MANUAL_ONLY = "manual_only"      # User activated only
    MOBILE_ONLY = "mobile_only"      # Laptop off

class GuidanceEngine:
    def __init__(self):
        self.ollama = OllamaClient(host='http://ollama:11434')
        self.logger = logging.getLogger(__name__)
        self.mode = GuidanceMode.FULL_AUTO

    def set_mode(self, mode: GuidanceMode):
        """Set guidance mode"""
        self.mode = mode
        self.logger.info(f"Guidance mode set to: {mode.value}")

    async def get_suggestion(self, context: dict, confidence_threshold=0.7):
        """Generate AI suggestion based on context"""
        try:
            # Analyze context
            analysis = self._analyze_context(context)
            
            if analysis['confidence'] < confidence_threshold:
                return {"suggestion": None, "confidence": 0}

            # Generate suggestion via LLM
            prompt = self._format_prompt(analysis)
            response = self.ollama.generate(
                model='llama2',
                prompt=prompt,
                stream=False
            )

            return {
                "success": True,
                "suggestion": response['response'],
                "confidence": analysis['confidence'],
                "responseTime": response.get('total_duration', 0)
            }
        except Exception as e:
            self.logger.error(f"Guidance generation error: {str(e)}")
            return {"success": False, "error": str(e)}

    def _analyze_context(self, context):
        """Analyze user context for errors/suggestions"""
        # Use YOLOv8 or custom logic
        return {
            "errorDetected": context.get('error_detected', False),
            "confidence": 0.85,
            "errorType": "syntax_error"
        }

    def _format_prompt(self, analysis):
        """Format prompt for LLM"""
        return f"""
        User is having a coding issue:
        Error Type: {analysis['errorType']}
        
        Provide helpful guidance to fix this issue.
        Keep response concise and actionable.
        """

# Global instance
guidance_engine = GuidanceEngine()
```

**Week 3 Deliverables:**
- ✅ Guidance modes (Auto, Manual, Mobile-only, Selective)
- ✅ AI suggestion generation
- ✅ Context analysis pipeline
- ✅ Error detection system
- ✅ Confidence scoring
- ✅ Real-time guidance overlay

**Estimated Hours**: 50 hours

---

## 📱 WEEK 4: Mobile Integration

**Goal**: Build React Native mobile app and cross-device sync

### Setup & Core Screens

```javascript
// Task: Initialize React Native Project
$ npx react-native init SUTRAMobileApp
$ cd SUTRAMobileApp
$ npm install @react-navigation/native @react-navigation/bottom-tabs
$ npm install axios redux @reduxjs/toolkit socket.io-client
$ npm install react-native-push-notification
```

```jsx
// Task: Home Screen
File: mobile/screens/HomeScreen.jsx (150 lines)

import React, { useEffect, useState } from 'react'
import { View, Text, TouchableOpacity, ScrollView } from 'react-native'
import { useSelector } from 'react-redux'
import DeviceStatus from '../components/DeviceStatus'
import NotificationCard from '../components/NotificationCard'

export default function HomeScreen() {
  const [devices, setDevices] = useState([])
  const [notifications, setNotifications] = useState([])

  useEffect(() => {
    fetchDevices()
    subscribeToNotifications()
  }, [])

  const fetchDevices = async () => {
    try {
      const response = await fetch('/api/devices/list')
      const data = await response.json()
      setDevices(data.devices)
    } catch (error) {
      console.error('Error fetching devices:', error)
    }
  }

  const subscribeToNotifications = async () => {
    // Setup Firebase Cloud Messaging for notifications
  }

  return (
    <ScrollView className="flex-1 bg-slate-900">
      <View className="p-4">
        <Text className="text-2xl font-bold text-white mb-4">
          🎯 SUTRA AI Mentor
        </Text>

        <View className="mb-6">
          <Text className="text-lg font-bold text-white mb-3">Your Devices</Text>
          {devices.map(device => (
            <DeviceStatus key={device.deviceId} device={device} />
          ))}
        </View>

        <TouchableOpacity className="bg-blue-600 rounded-lg p-4">
          <Text className="text-white font-bold text-center">
            💬 Ask for Guidance
          </Text>
        </TouchableOpacity>

        <View className="mt-6">
          <Text className="text-lg font-bold text-white mb-3">Notifications</Text>
          {notifications.map(notif => (
            <NotificationCard key={notif.id} notification={notif} />
          ))}
        </View>
      </View>
    </ScrollView>
  )
}
```

**Week 4 Deliverables:**
- ✅ React Native project setup
- ✅ Core screens (Home, Guidance, Settings, Status)
- ✅ Device sync integration
- ✅ Push notifications
- ✅ Offline support (SQLite)
- ✅ Cross-device commands

**Estimated Hours**: 45 hours

---

## 🚀 WEEK 5: Deployment & Testing

### Staging Deployment

```bash
# Task: Deploy to staging
$ docker-compose -f docker-compose.staging.yml up -d

# Task: Run test suites
$ npm run test:settings
$ npm run test:screen-monitoring
$ npm run test:guidance
$ npm run test:devices

# Task: Performance testing
$ npm run test:performance
$ npm run test:load

# Task: Security audit
$ npm audit
$ npm run security:scan
```

### Customer Onboarding

```
Week 5 Deliverables:
- ✅ Staging environment
- ✅ Documentation
- ✅ Admin panel
- ✅ Customer setup wizard
- ✅ Load testing (100+ concurrent users)
- ✅ Security certification
- ✅ SLA documentation
- ✅ Support processes
```

---

## 📊 Timeline Summary

```
June 10-14 (Week 1):  Settings Panel ✅
June 17-21 (Week 2):  Screen Monitoring ✅
June 24-28 (Week 3):  AI Guidance ✅
July 1-5   (Week 4):  Mobile App ✅
July 8-12  (Week 5):  Deployment ✅

Total: 225 developer hours
Team: 2-3 developers
Status: 5-week sprint
```

---

## 🎯 Success Criteria

```
After Phase 2:
✅ Settings fully functional with all toggles
✅ Screen monitoring at <1s latency
✅ 30fps video streaming
✅ AI guidance < 2sec response time
✅ Mobile app fully synced
✅ 95% uptime in staging
✅ All security checks passed
✅ 100+ concurrent users tested
✅ Documentation complete
✅ Ready for customer deployment
```

---

**Ready to begin Phase 2!** 🚀

Next: Start Week 1 on June 10, 2026

