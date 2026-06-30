const express = require('express');
const router = express.Router();
const multer = require('multer');
const { storage } = require('../config/cloudinary');
const { protect, authorize } = require('../middlewares/auth');
const {
  uploadManuscript,
  analyzeManuscript,
  getJobStatus,
} = require('../controllers/manuscriptController');

const upload = multer({ storage });

router.post(
  '/upload',
  protect,
  authorize('author', 'admin'),
  upload.single('manuscript'),
  uploadManuscript
);

router.post(
  '/:id/analyze',
  protect,
  authorize('author', 'admin'),
  analyzeManuscript
);

router.get(
  '/jobs/:jobId',
  protect,
  authorize('author', 'admin'),
  getJobStatus
);

module.exports = router;
