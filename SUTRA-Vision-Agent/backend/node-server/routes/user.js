/**
 * User Routes
 */

const express = require('express');
const router = express.Router();

router.get('/profile', (req, res) => {
  res.json({ message: 'User profile endpoint' });
});

router.put('/profile', (req, res) => {
  res.json({ message: 'Update profile endpoint' });
});

module.exports = router;
