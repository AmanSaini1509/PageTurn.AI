const { Worker } = require('bullmq');
  const axios = require('axios');
  const Job = require('../models/Job');
  const Manuscript = require('../models/Manuscript');
  const Analysis = require('../models/analysis');
  const { connection } = require('../config/bullmq');

  const worker = new Worker('manuscript-analysis', async (job) => {
    const { manuscriptId, pdfUrl } = job.data;
    try {
      // 1. Update DB state to 'ingestion'
      await Job.findOneAndUpdate({ job_id: job.id }, { current_step: 'ingestion' });

      // 2. Call Python FastAPI worker
      const response = await axios.post(`${process.env.AI_WORKER_URL || 'http://127.0.0.1:8000'}/analyze`, {
        job_id: job.id,
        manuscript_id: manuscriptId,
        file_url: pdfUrl
      });

      const { result } = response.data;

      // 3. Save final analysis results to DB
      await Analysis.create({
        job_id: job.id,
        manuscript_id: manuscriptId,
        metadata: {
          genre: result.genre,
          summary: result.summary,
          themes: result.themes,
          characters: result.characters
        },
        structureAnalysis: result.structure_feedback,
        editingAnalysis: result.editing_feedback,
        criticAnalysis: result.critic_feedback
      });

      // 4. Update status to completed
      await Job.findOneAndUpdate({ job_id: job.id }, { current_step: 'completed' });
      await Manuscript.findByIdAndUpdate(manuscriptId, { status: 'analysed' });

    } catch (error) {
      console.error(`Job ${job.id} failed:`, error);
      await Job.findOneAndUpdate({ job_id: job.id }, { current_step: 'failed' }); // Add failed to Job schema or handle
      await Manuscript.findByIdAndUpdate(manuscriptId, { status: 'failed' });
      throw error;
    }
  }, { connection });