const mongoose = require('mongoose');

const jobSchema = new mongoose.Schema(
  {
    job_id: {
      type: String,
      required: true,
      unique: true,
    },
    manuscript_id: {
      type: mongoose.Schema.Types.ObjectId,
      ref: 'Manuscript',
      required: true,
    },
    current_step: {
      type: String,
      enum: ['pending', 'ingestion', 'extracting', 'structuring', 'editing', 'evaluating', 'completed'],
      default: 'pending',
    },
  },
  {
    timestamps: true,
  }
);

const Job = mongoose.model('Job', jobSchema);

module.exports = Job;
