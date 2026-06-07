/**
 * Health Check Routes
 */

const express = require('express');
const router = express.Router();

router.get('/', (req, res) => {
  res.json({
    status: 'healthy',
    timestamp: new Date().toISOString(),
    uptime: process.uptime(),
    environment: process.env.NODE_ENV
  });
});

router.get('/ready', (req, res) => {
  // Add database and service checks here
  res.json({ ready: true });
});

module.exports = router;
