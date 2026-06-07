/**
 * Vision Routes - Screen monitoring and visual guidance
 */

const express = require('express');
const router = express.Router();

router.post('/capture', (req, res) => {
  res.json({ message: 'Capture screen endpoint' });
});

router.post('/analyze', (req, res) => {
  res.json({ message: 'Analyze screen endpoint' });
});

router.post('/annotate', (req, res) => {
  res.json({ message: 'Add annotations endpoint' });
});

module.exports = router;
