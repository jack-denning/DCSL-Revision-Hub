/* IB Mathematics: Analysis and Approaches HL: the booklets shown on this course's hub.
   Test area. Progress keys for the HL booklets start with "aahl-".
   TOPICS: one row per department AA HL revision booklet (H1–H17, the AHL content), matching the PDFs students already have.
   CORE and FOUNDATIONS: the AA SL booklets and the bridging booklets. They are the same pages as on the SL hub
   (../aa-sl/booklet.html), so a student's progress on them is shared between the SL and HL hubs.
   refs = syllabus sections (AA guide, first assessment 2021), as listed on each booklet's front page.
   To add or change a booklet: edit its spec in aa-hl/tools/specs_*.py, run python3 aa-hl/tools/build.py and node aa-hl/tools/test.js. */
const SITE_VERSION = '2026-12-10a';
const STORE = 'aahl-';
const COURSE_SHORT = 'AA HL';

const AREAS = {
  num:   { name: 'Number and algebra',          color: '#1f5fa8', tint: '#dbe8f6' },
  fun:   { name: 'Functions',                   color: '#0b7568', tint: '#d4efe9' },
  geo:   { name: 'Geometry and trigonometry',   color: '#ad520a', tint: '#fbe5d1' },
  stat:  { name: 'Statistics and probability',  color: '#6a3fb5', tint: '#e8dff8' },
  calc:  { name: 'Calculus',                    color: '#a8294f', tint: '#f8dce5' }
};

const TOPICS = [
  { id: 'H1', num: 'H1', name: 'Counting, extended binomial theorem and partial fractions', area: 'num', refs: 'AHL 1.10, 1.11', file: 'booklets/H01-counting-binomial-partial-fractions.js', pdf: 'pdfs/AA-HL-H01-counting-extended-binomial-and-partial-fractions.pdf' },
  { id: 'H2', num: 'H2', name: 'Complex numbers: Cartesian form', area: 'num', refs: 'AHL 1.12', file: 'booklets/H02-complex-cartesian.js', pdf: 'pdfs/AA-HL-H02-complex-numbers-cartesian-form.pdf' },
  { id: 'H3', num: 'H3', name: 'Complex numbers: polar form and De Moivre’s theorem', area: 'num', refs: 'AHL 1.13, 1.14', file: 'booklets/H03-complex-polar-de-moivre.js', pdf: 'pdfs/AA-HL-H03-complex-numbers-polar-form-and-de-moivre.pdf' },
  { id: 'H4', num: 'H4', name: 'Proof and systems of linear equations', area: 'num', refs: 'AHL 1.15, 1.16', file: 'booklets/H04-proof-systems.js', pdf: 'pdfs/AA-HL-H04-proof-and-systems-of-linear-equations.pdf' },
  { id: 'H5', num: 'H5', name: 'Polynomial functions', area: 'fun', refs: 'AHL 2.12', file: 'booklets/H05-polynomials.js', pdf: 'pdfs/AA-HL-H05-polynomial-functions.pdf' },
  { id: 'H6', num: 'H6', name: 'Rational functions and further graphs', area: 'fun', refs: 'AHL 2.13, 2.14, 2.16', file: 'booklets/H06-rational-further-graphs.js', pdf: 'pdfs/AA-HL-H06-rational-functions-and-further-graphs.pdf' },
  { id: 'H7', num: 'H7', name: 'Inequalities and modulus equations', area: 'fun', refs: 'AHL 2.15, 2.16', file: 'booklets/H07-inequalities-modulus.js', pdf: 'pdfs/AA-HL-H07-inequalities-and-modulus-equations.pdf' },
  { id: 'H8', num: 'H8', name: 'Further trigonometry', area: 'geo', refs: 'AHL 3.9, 3.10, 3.11', file: 'booklets/H08-further-trigonometry.js', pdf: 'pdfs/AA-HL-H08-further-trigonometry.pdf' },
  { id: 'H9', num: 'H9', name: 'Vectors and the scalar product', area: 'geo', refs: 'AHL 3.12, 3.13', file: 'booklets/H09-vectors-scalar-product.js', pdf: 'pdfs/AA-HL-H09-vectors-and-the-scalar-product.pdf' },
  { id: 'H10', num: 'H10', name: 'Vector equations of lines', area: 'geo', refs: 'AHL 3.14, 3.15', file: 'booklets/H10-vector-lines.js', pdf: 'pdfs/AA-HL-H10-vector-equations-of-lines.pdf' },
  { id: 'H11', num: 'H11', name: 'Vector product and planes', area: 'geo', refs: 'AHL 3.16, 3.17, 3.18', file: 'booklets/H11-vector-product-planes.js', pdf: 'pdfs/AA-HL-H11-vector-product-and-planes.pdf' },
  { id: 'H12', num: 'H12', name: 'Bayes’ theorem and continuous random variables', area: 'stat', refs: 'AHL 4.13, 4.14', file: 'booklets/H12-bayes-continuous.js', pdf: 'pdfs/AA-HL-H12-bayes-theorem-and-continuous-random-variables.pdf' },
  { id: 'H13', num: 'H13', name: 'Limits, implicit differentiation and related rates', area: 'calc', refs: 'AHL 5.12, 5.13, 5.14', file: 'booklets/H13-limits-implicit-related-rates.js', pdf: 'pdfs/AA-HL-H13-limits-implicit-differentiation-and-related-rates.pdf' },
  { id: 'H14', num: 'H14', name: 'Further differentiation and integration', area: 'calc', refs: 'AHL 5.15, 5.16', file: 'booklets/H14-further-calculus.js', pdf: 'pdfs/AA-HL-H14-further-differentiation-and-integration.pdf' },
  { id: 'H15', num: 'H15', name: 'Areas and volumes of revolution', area: 'calc', refs: 'AHL 5.17', file: 'booklets/H15-areas-volumes.js', pdf: 'pdfs/AA-HL-H15-areas-and-volumes-of-revolution.pdf' },
  { id: 'H16', num: 'H16', name: 'Differential equations', area: 'calc', refs: 'AHL 5.18', file: 'booklets/H16-differential-equations.js', pdf: 'pdfs/AA-HL-H16-differential-equations.pdf' },
  { id: 'H17', num: 'H17', name: 'Maclaurin series', area: 'calc', refs: 'AHL 5.19', file: 'booklets/H17-maclaurin-series.js', pdf: 'pdfs/AA-HL-H17-maclaurin-series.pdf' }
];

/* The SL core booklets, shown on the HL hub and opened on the SL pages (progress keys "aasl-"). */
const CORE_STORE = 'aasl-';
const CORE_BASE = '../aa-sl/';
const CORE = [
  { id: '1', num: '1', name: 'Exponents, logarithms and standard form', area: 'num' },
  { id: '2', num: '2', name: 'Sequences, series and financial applications', area: 'num' },
  { id: '3', num: '3', name: 'The binomial theorem and proof', area: 'num' },
  { id: '4', num: '4', name: 'Straight lines and functions', area: 'fun' },
  { id: '4B', num: '4B', name: 'Straight lines and functions: further practice', area: 'fun' },
  { id: '5', num: '5', name: 'Graphs, key features and transformations', area: 'fun' },
  { id: '6', num: '6', name: 'Quadratic functions', area: 'fun' },
  { id: '7', num: '7', name: 'Rational, exponential and logarithmic functions', area: 'fun' },
  { id: '8', num: '8', name: '3D geometry and right-angled trigonometry', area: 'geo' },
  { id: '9', num: '9', name: 'Sine and cosine rules, radians, arcs and sectors', area: 'geo' },
  { id: '10', num: '10', name: 'Unit circle, exact values and identities', area: 'geo' },
  { id: '11', num: '11', name: 'Trigonometric functions and equations', area: 'geo' },
  { id: '12', num: '12', name: 'Sampling and presenting data', area: 'stat' },
  { id: '13', num: '13', name: 'Averages, spread, correlation and regression', area: 'stat' },
  { id: '14', num: '14', name: 'Probability', area: 'stat' },
  { id: '15', num: '15', name: 'Discrete random variables and the binomial distribution', area: 'stat' },
  { id: '16', num: '16', name: 'The normal distribution', area: 'stat' },
  { id: '17', num: '17', name: 'Introduction to differentiation', area: 'calc' },
  { id: '18', num: '18', name: 'Chain, product and quotient rules', area: 'calc' },
  { id: '19', num: '19', name: 'Stationary points, inflexion and optimisation', area: 'calc' },
  { id: '20', num: '20', name: 'Integration and areas', area: 'calc' },
  { id: '21', num: '21', name: 'Kinematics', area: 'calc' }
];

const FOUNDATION_AREA = { name: 'Foundations', color: '#4b5563', tint: '#e5e7eb' };
const FOUNDATIONS = [
  { id: 'B1', num: 'B1', name: 'Number' }, { id: 'B2', num: 'B2', name: 'Indices and surds' }, { id: 'B3', num: 'B3', name: 'Algebraic manipulation' },
  { id: 'B4', num: 'B4', name: 'Rearranging and substitution' }, { id: 'B5', num: 'B5', name: 'Linear equations, inequalities and sets' },
  { id: 'B6', num: 'B6', name: 'Quadratics' }, { id: 'B7', num: 'B7', name: 'Straight lines and coordinates' }, { id: 'B8', num: 'B8', name: 'Functions and graphs' },
  { id: 'B9', num: 'B9', name: 'Trigonometry and mensuration' }, { id: 'B10', num: 'B10', name: 'Data, probability and rates' }
];
