const Joi = require('joi');

const uploadManuscriptSchema = Joi.object({
  title: Joi.string().required(),
});

module.exports = {
  uploadManuscriptSchema,
};
