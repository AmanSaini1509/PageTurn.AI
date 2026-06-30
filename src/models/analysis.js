const mongoose = require('mongoose');

const analysisSchema = new mongoose.Schema({
    job_id: {
        type: String,
        required: true,
        unique: true
    },
    manuscript_id: {
        type: mongoose.Schema.Types.ObjectId,
        ref: "Manuscript",
        required: true
    },
    metadata: {
        type: mongoose.Schema.Types.Mixed,
        default: null,
    },

  structureAnalysis: {
        type: mongoose.Schema.Types.Mixed,
        default: null,
    },

  editingAnalysis: {
        type: mongoose.Schema.Types.Mixed,
        default: null,
    },

  criticAnalysis: {
        type: mongoose.Schema.Types.Mixed,
        default: null,
    }
}, {timestamps: true})

const Analysis = mongoose.model('Analysis', analysisSchema);
module.exports = Analysis