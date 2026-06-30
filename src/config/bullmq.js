const { Queue } = require('bullmq');
const IORedis = require('ioredis');
const dotenv = require('dotenv');

dotenv.config();

const connection = new IORedis({
  host: process.env.REDIS_HOST || '127.0.0.1',
  port: process.env.REDIS_PORT || 6379,
  maxRetriesPerRequest: null,
});

const manuscriptAnalysisQueue = new Queue('manuscript-analysis', {
  connection,
});

module.exports = {
  manuscriptAnalysisQueue,
  connection,
};
