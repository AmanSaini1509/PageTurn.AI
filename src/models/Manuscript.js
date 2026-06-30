const mongoose = require('mongoose');

const manuscriptSchema = new mongoose.Schema(
  {
    authorId: {
      type: mongoose.Schema.Types.ObjectId,
      ref: 'User',
      required: true,
    },
    title: {
      type: String,
      required: true,
    },
    cloudinaryUrl: {
      type: String,
      required: true,
    },
    cloudinaryPublicId: {
      type: String,
      required: true,
    },
    status: {
      type: String,
      enum: ['pending', 'processing', 'analysed', 'failed'],
      default: 'pending',
    },
  },
  {
    timestamps: true,
  }
);

const Manuscript = mongoose.model('Manuscript', manuscriptSchema);

module.exports = Manuscript;
