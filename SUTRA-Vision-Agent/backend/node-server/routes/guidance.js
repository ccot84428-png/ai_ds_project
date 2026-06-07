/**
 * Guidance Routes - AI Mentoring endpoints
 */

const express = require('express');
const router = express.Router();

router.post('/ask', (req, res) => {
  res.json({ message: 'Ask guidance endpoint' });
});

router.post('/step-by-step', (req, res) => {
  res.json({ message: 'Step-by-step guidance endpoint' });
});

router.get('/context', (req, res) => {
  res.json({ message: 'Get context endpoint' });
});

module.exports = router;
