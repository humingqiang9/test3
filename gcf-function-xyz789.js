/**
 * Google Cloud Function that returns 'Hello from GCF'
 *
 * @param {object} req Cloud Function request context.
 * @param {object} res Cloud Function response context.
 */
exports.helloGCF = (req, res) => {
  res.send('Hello from GCF');
};