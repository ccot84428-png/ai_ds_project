/**
 * SUTRA Vision Agent - Express.js Backend Server
 * Advanced AI-Powered Digital Mentor
 */

require('dotenv').config();
const express = require('express');
const cors = require('cors');
const helmet = require('helmet');
const rateLimit = require('express-rate-limit');
const morgan = require('morgan');
const path = require('path');
const http = require('http');
const socketIO = require('socket.io');

// Import routes and middleware
const authRoutes = require('./routes/auth');
const userRoutes = require('./routes/user');
const guidanceRoutes = require('./routes/guidance');
const memoryRoutes = require('./routes/memory');
const tradingRoutes = require('./routes/trading');
const visionRoutes = require('./routes/vision');
const linksRoutes = require('./routes/links');
const healthRoutes = require('./routes/health');

// Logger setup
const logger = require('./utils/logger');

const app = express();
const server = http.createServer(app);
const io = socketIO(server, {
  cors: {
    origin: process.env.SOCKET_IO_CORS_ORIGIN || 'http://localhost:5173',
    methods: ['GET', 'POST']
  }
});

// ============================================================
// MIDDLEWARE - Security & Optimization
// ============================================================

// Helmet for security headers
app.use(helmet());

// CORS configuration
app.use(cors({
  origin: process.env.NODE_ENV === 'production' 
    ? 'https://sutra-vision-agent.com' 
    : ['http://localhost:5173', 'http://localhost:3000'],
  credentials: true
}));

// Rate limiting
const limiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 minutes
  max: 100, // limit each IP to 100 requests per windowMs
  message: 'बहुत सारे requests भेजे गए हैं, कृपया बाद में प्रयास करें।'
});

app.use('/api/', limiter);

// Body parsing
app.use(express.json({ limit: '10mb' }));
app.use(express.urlencoded({ limit: '10mb', extended: true }));

// Logging
app.use(morgan(':method :url :status :res[content-length] - :response-time ms'));

// ============================================================
// API ROUTES
// ============================================================

// Health check
app.use('/health', healthRoutes);
app.use('/api/health', healthRoutes);

// Authentication
app.use('/api/auth', authRoutes);

// User management
app.use('/api/user', userRoutes);

// Guidance & mentoring
app.use('/api/guidance', guidanceRoutes);

// Memory management
app.use('/api/memory', memoryRoutes);

// Trading features
app.use('/api/trading', tradingRoutes);

// Vision & screen monitoring
app.use('/api/vision', visionRoutes);

// Link Generator & Downloads
app.use('/api/links', linksRoutes);

// ============================================================
// SOCKET.IO EVENT HANDLERS
// ============================================================

io.on('connection', (socket) => {
  logger.info(`User connected: ${socket.id}`);

  // Live screen events
  socket.on('screen-update', (data) => {
    socket.broadcast.emit('screen-update', data);
  });

  // Guidance events
  socket.on('request-guidance', (query) => {
    logger.info(`Guidance requested: ${query}`);
    socket.emit('guidance-response', { message: 'Processing...' });
  });

  // Memory events
  socket.on('memory-update', (data) => {
    socket.broadcast.emit('memory-updated', data);
  });

  socket.on('disconnect', () => {
    logger.info(`User disconnected: ${socket.id}`);
  });
});

// ============================================================
// ERROR HANDLING
// ============================================================

// 404 handler
app.use((req, res) => {
  res.status(404).json({
    success: false,
    message: 'API endpoint नहीं मिला।',
    path: req.path
  });
});

// Global error handler
app.use((err, req, res, next) => {
  logger.error('Error:', err);

  const status = err.status || 500;
  const message = err.message || 'Internal Server Error';

  res.status(status).json({
    success: false,
    status,
    message,
    error: process.env.NODE_ENV === 'development' ? err : {}
  });
});

// ============================================================
// SERVER START
// ============================================================

const PORT = process.env.PORT || 3000;
const HOST = process.env.HOST || '0.0.0.0';

server.listen(PORT, HOST, () => {
  logger.info(`
    ╔═══════════════════════════════════════════════════════╗
    ║                                                       ║
    ║  🚀 SUTRA Vision Agent Backend Server                ║
    ║     Advanced AI-Powered Digital Mentor               ║
    ║                                                       ║
    ║  Server running at: http://${HOST}:${PORT}                 ║
    ║  Environment: ${process.env.NODE_ENV}                       ║
    ║  WebSocket: ws://localhost:${process.env.SOCKET_IO_PORT || 3001}     ║
    ║                                                       ║
    ╚═══════════════════════════════════════════════════════╝
  `);
});

// Graceful shutdown
process.on('SIGTERM', () => {
  logger.info('SIGTERM signal received: closing HTTP server');
  server.close(() => {
    logger.info('HTTP server closed');
    process.exit(0);
  });
});

module.exports = { app, io };
