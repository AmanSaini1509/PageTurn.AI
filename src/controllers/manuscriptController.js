const mongoose = require('mongoose');
const Manuscript = require('../models/Manuscript');
const Job = require('../models/Job');
const { manuscriptAnalysisQueue } = require('../config/bullmq');
const { uploadManuscriptSchema } = require('../validators/manuscriptValidator');

const uploadManuscript = async (req, res) => {
  try {
    const { error } = uploadManuscriptSchema.validate(req.body);
    if (error) {
      return res.status(400).json({ message: error.details[0].message });
    }

    if (!req.file) {
      return res.status(400).json({ message: 'Please upload a manuscript file' });
    }

    const { title } = req.body;
    const authorId = req.user._id;

    const manuscript = await Manuscript.create({
      authorId,
      title,
      cloudinaryUrl: req.file.path,
      cloudinaryPublicId: req.file.filename,
      status: 'pending',
    });

    res.status(201).json(manuscript);
  } catch (error) {
    res.status(500).json({ message: error.message });
  }
};

const analyzeManuscript = async (req, res) => {
  try {
    const manuscriptId = req.params.id;
    const manuscript = await Manuscript.findById(manuscriptId);

    if (!manuscript) {
      return res.status(404).json({ message: 'Manuscript not found' });
    }

    // Check if the user is the author or an admin
    if (
      manuscript.authorId.toString() !== req.user._id.toString() &&
      req.user.role !== 'admin'
    ) {
      return res.status(403).json({ message: 'Not authorized to analyze this manuscript' });
    }

    // Create a job in BullMQ
    const jobData = {
      manuscriptId: manuscript._id,
      title: manuscript.title,
      pdfUrl: manuscript.cloudinaryUrl,
    };

    const bullJob = await manuscriptAnalysisQueue.add('analyze', jobData);

    // Store job data in MongoDB
    const job = await Job.create({
      job_id: bullJob.id,
      manuscript_id: manuscript._id,
      current_step: 'pending',
    });

    // Update manuscript status
    manuscript.status = 'processing';
    await manuscript.save();

    res.status(200).json({
      message: 'Analysis job created',
      jobId: job.job_id,
      mongoJobId: job._id,
    });
  } catch (error) {
    res.status(500).json({ message: error.message });
  }
};

const getJobStatus = async (req, res) => {
  try {
    const { jobId } = req.params;

    // Search by BullMQ job_id first, then mongoose _id
    let job = await Job.findOne({ job_id: jobId });
    if (!job && mongoose.Types.ObjectId.isValid(jobId)) {
      job = await Job.findById(jobId);
    }

    if (!job) {
      return res.status(404).json({ message: 'Job not found' });
    }

    const manuscript = await Manuscript.findById(job.manuscript_id);
    if (!manuscript) {
      return res.status(404).json({ message: 'Associated manuscript not found' });
    }

    // Authorization check
    if (
      manuscript.authorId.toString() !== req.user._id.toString() &&
      req.user.role !== 'admin'
    ) {
      return res.status(403).json({ message: 'Not authorized to view this job status' });
    }

    res.status(200).json({
      job_id: job.job_id,
      mongo_job_id: job._id,
      manuscript_id: job.manuscript_id,
      current_step: job.current_step,
      updatedAt: job.updatedAt,
      createdAt: job.createdAt,
    });
  } catch (error) {
    res.status(500).json({ message: error.message });
  }
};

module.exports = {
  uploadManuscript,
  analyzeManuscript,
  getJobStatus,
};
