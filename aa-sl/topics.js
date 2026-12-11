/* IB Mathematics: Analysis and Approaches SL: the booklets shown on this course's hub.
   Test area: not linked from the 0606 hub. Progress keys start with "aasl-".
   One row per department AA SL revision booklet (Topics 1–21, plus 4B), matching the PDFs students already have.
   refs = syllabus sections (AA guide, first assessment 2021), as listed on each booklet's front page.
   Aimed at students at the end of the course; a version that follows the teaching order may come later.
   To add a booklet: write its spec in aa-sl/tools/specs_*.py, run python3 aa-sl/tools/build.py and node aa-sl/tools/test.js,
   copy its PDF into aa-sl/pdfs/, then fill in "file" and "pdf" below. */
const SITE_VERSION = '2026-12-11c';
const STORE = 'aasl-';
const COURSE_SHORT = 'AA SL';

const AREAS = {
  num:   { name: 'Number and algebra',          color: '#1f5fa8', tint: '#dbe8f6' },
  fun:   { name: 'Functions',                   color: '#0b7568', tint: '#d4efe9' },
  geo:   { name: 'Geometry and trigonometry',   color: '#ad520a', tint: '#fbe5d1' },
  stat:  { name: 'Statistics and probability',  color: '#6a3fb5', tint: '#e8dff8' },
  calc:  { name: 'Calculus',                    color: '#a8294f', tint: '#f8dce5' }
};

const TOPICS = [
  { id: '1', num: '1', name: 'Exponents, logarithms and standard form', area: 'num', refs: 'SL 1.1, 1.5, 1.7', file: 'booklets/01-exponents-logarithms.js', pdf: 'pdfs/AA-SL-01-exponents-logarithms-standard-form.pdf' },
  { id: '2', num: '2', name: 'Sequences, series and financial applications', area: 'num', refs: 'SL 1.2, 1.3, 1.4, 1.8', file: 'booklets/02-sequences-series-finance.js', pdf: 'pdfs/AA-SL-02-sequences-series-financial-applications.pdf' },
  { id: '3', num: '3', name: 'The binomial theorem and proof', area: 'num', refs: 'SL 1.6, 1.9', file: 'booklets/03-binomial-proof.js', pdf: 'pdfs/AA-SL-03-binomial-theorem-and-proof.pdf' },
  { id: '4', num: '4', name: 'Straight lines and functions', area: 'fun', refs: 'SL 2.1, 2.2, 2.5', file: 'booklets/04-straight-lines-functions.js', pdf: 'pdfs/AA-SL-04-straight-lines-and-functions.pdf' },
  { id: '4B', num: '4B', name: 'Straight lines and functions: further practice', area: 'fun', refs: 'SL 2.1–2.5', file: 'booklets/04B-straight-lines-functions-further.js', pdf: 'pdfs/AA-SL-04B-straight-lines-and-functions-further-practice.pdf' },
  { id: '5', num: '5', name: 'Graphs, key features and transformations', area: 'fun', refs: 'SL 2.3, 2.4, 2.11', file: 'booklets/05-graphs-transformations.js', pdf: 'pdfs/AA-SL-05-graphs-key-features-and-transformations.pdf' },
  { id: '6', num: '6', name: 'Quadratic functions', area: 'fun', refs: 'SL 2.6, 2.7', file: 'booklets/06-quadratic-functions.js', pdf: 'pdfs/AA-SL-06-quadratic-functions.pdf' },
  { id: '7', num: '7', name: 'Rational, exponential and logarithmic functions', area: 'fun', refs: 'SL 2.8, 2.9, 2.10', file: 'booklets/07-rational-exp-log-functions.js', pdf: 'pdfs/AA-SL-07-rational-exponential-and-logarithmic-functions.pdf' },
  { id: '8', num: '8', name: '3D geometry and right-angled trigonometry', area: 'geo', refs: 'SL 3.1, 3.3', file: 'booklets/08-3d-geometry-trigonometry.js', pdf: 'pdfs/AA-SL-08-3d-geometry-and-right-angled-trigonometry.pdf' },
  { id: '9', num: '9', name: 'Sine and cosine rules, radians, arcs and sectors', area: 'geo', refs: 'SL 3.2, 3.4, 3.5', file: 'booklets/09-sine-cosine-rules-radians.js', pdf: 'pdfs/AA-SL-09-sine-and-cosine-rules-radians-arcs-and-sectors.pdf' },
  { id: '10', num: '10', name: 'Unit circle, exact values and identities', area: 'geo', refs: 'SL 3.5, 3.6', file: 'booklets/10-unit-circle-identities.js', pdf: 'pdfs/AA-SL-10-unit-circle-exact-values-and-identities.pdf' },
  { id: '11', num: '11', name: 'Trigonometric functions and equations', area: 'geo', refs: 'SL 3.7, 3.8', file: 'booklets/11-trig-functions-equations.js', pdf: 'pdfs/AA-SL-11-trigonometric-functions-and-equations.pdf' },
  { id: '12', num: '12', name: 'Sampling and presenting data', area: 'stat', refs: 'SL 4.1, 4.2', file: 'booklets/12-sampling-presenting-data.js', pdf: 'pdfs/AA-SL-12-sampling-and-presenting-data.pdf' },
  { id: '13', num: '13', name: 'Averages, spread, correlation and regression', area: 'stat', refs: 'SL 4.3, 4.4, 4.10', file: 'booklets/13-averages-spread-regression.js', pdf: 'pdfs/AA-SL-13-averages-spread-correlation-and-regression.pdf' },
  { id: '14', num: '14', name: 'Probability', area: 'stat', refs: 'SL 4.5, 4.6, 4.11', file: 'booklets/14-probability.js', pdf: 'pdfs/AA-SL-14-probability.pdf' },
  { id: '15', num: '15', name: 'Discrete random variables and the binomial distribution', area: 'stat', refs: 'SL 4.7, 4.8', file: 'booklets/15-discrete-binomial.js', pdf: 'pdfs/AA-SL-15-discrete-random-variables-and-the-binomial-distribution.pdf' },
  { id: '16', num: '16', name: 'The normal distribution', area: 'stat', refs: 'SL 4.9, 4.12', file: 'booklets/16-normal-distribution.js', pdf: 'pdfs/AA-SL-16-the-normal-distribution.pdf' },
  { id: '17', num: '17', name: 'Introduction to differentiation', area: 'calc', refs: 'SL 5.1, 5.2, 5.3, 5.4', file: 'booklets/17-introduction-differentiation.js', pdf: 'pdfs/AA-SL-17-introduction-to-differentiation.pdf' },
  { id: '18', num: '18', name: 'Chain, product and quotient rules', area: 'calc', refs: 'SL 5.6, 5.7', file: 'booklets/18-chain-product-quotient.js', pdf: 'pdfs/AA-SL-18-chain-product-and-quotient-rules.pdf' },
  { id: '19', num: '19', name: 'Stationary points, inflexion and optimisation', area: 'calc', refs: 'SL 5.7, 5.8', file: 'booklets/19-stationary-points-optimisation.js', pdf: 'pdfs/AA-SL-19-stationary-points-inflexion-and-optimisation.pdf' },
  { id: '20', num: '20', name: 'Integration and areas', area: 'calc', refs: 'SL 5.5, 5.10, 5.11', file: 'booklets/20-integration-areas.js', pdf: 'pdfs/AA-SL-20-integration-and-areas.pdf' },
  { id: '21', num: '21', name: 'Kinematics', area: 'calc', refs: 'SL 5.9', file: 'booklets/21-kinematics.js', pdf: 'pdfs/AA-SL-21-kinematics.pdf' }
];

/* Foundations: the department's IGCSE→IB bridging booklets (B1–B10). */
const FOUNDATION_AREA = { name: 'Foundations', color: '#4b5563', tint: '#e5e7eb' };

const FOUNDATIONS = [
  { id: 'B1', num: 'B1', name: 'Number', file: 'booklets/B1-number.js', pdf: 'pdfs/IB-Bridging-B1-number.pdf' },
  { id: 'B2', num: 'B2', name: 'Indices and surds', file: 'booklets/B2-indices-surds.js', pdf: 'pdfs/IB-Bridging-B2-indices-and-surds.pdf' },
  { id: 'B3', num: 'B3', name: 'Algebraic manipulation', file: 'booklets/B3-algebraic-manipulation.js', pdf: 'pdfs/IB-Bridging-B3-algebraic-manipulation.pdf' },
  { id: 'B4', num: 'B4', name: 'Rearranging and substitution', file: 'booklets/B4-rearranging-substitution.js', pdf: 'pdfs/IB-Bridging-B4-rearranging-and-substitution.pdf' },
  { id: 'B5', num: 'B5', name: 'Linear equations, inequalities and sets', file: 'booklets/B5-linear-equations-inequalities-sets.js', pdf: 'pdfs/IB-Bridging-B5-linear-equations-inequalities-and-sets.pdf' },
  { id: 'B6', num: 'B6', name: 'Quadratics', file: 'booklets/B6-quadratics.js', pdf: 'pdfs/IB-Bridging-B6-quadratics.pdf' },
  { id: 'B7', num: 'B7', name: 'Straight lines and coordinates', file: 'booklets/B7-straight-lines-coordinates.js', pdf: 'pdfs/IB-Bridging-B7-straight-lines-and-coordinates.pdf' },
  { id: 'B8', num: 'B8', name: 'Functions and graphs', file: 'booklets/B8-functions-graphs.js', pdf: 'pdfs/IB-Bridging-B8-functions-and-graphs.pdf' },
  { id: 'B9', num: 'B9', name: 'Trigonometry and mensuration', file: 'booklets/B9-trigonometry-mensuration.js', pdf: 'pdfs/IB-Bridging-B9-trigonometry-and-mensuration.pdf' },
  { id: 'B10', num: 'B10', name: 'Data, probability and rates', file: 'booklets/B10-data-probability-rates.js', pdf: 'pdfs/IB-Bridging-B10-data-probability-and-rates.pdf' }
];
