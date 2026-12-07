/* The list of topics shown on the hub.
   To add a booklet: put its file in booklets/ and its PDF in pdfs/, then fill in "file" and "pdf" on its line below. */
const SITE_VERSION = '2026-12-07b';

const AREAS = {
  alg:   { name: 'Algebra and functions',        color: '#1f5fa8', tint: '#dbe8f6' },
  coord: { name: 'Coordinate geometry',          color: '#0b7568', tint: '#d4efe9' },
  trig:  { name: 'Trigonometry',                 color: '#ad520a', tint: '#fbe5d1' },
  disc:  { name: 'Series, counting and vectors', color: '#6a3fb5', tint: '#e8dff8' },
  calc:  { name: 'Calculus',                     color: '#a8294f', tint: '#f8dce5' }
};

const TOPICS = [
  { id: '01',  num: '1',   name: 'Functions',                             area: 'alg',   file: 'booklets/01-functions.js',                     pdf: 'pdfs/0606-01-functions.pdf' },
  { id: '02',  num: '2',   name: 'Quadratic functions',                   area: 'alg',   file: 'booklets/02-quadratic-functions.js',           pdf: 'pdfs/0606-02-quadratic-functions.pdf' },
  { id: '03',  num: '3',   name: 'Factors of polynomials',                area: 'alg',   file: 'booklets/03-factors-of-polynomials.js',        pdf: 'pdfs/0606-03-factors-of-polynomials.pdf' },
  { id: '04',  num: '4',   name: 'Equations, inequalities and graphs',    area: 'alg',   file: 'booklets/04-equations-inequalities-graphs.js', pdf: 'pdfs/0606-04-equations-inequalities-graphs.pdf' },
  { id: '05',  num: '5',   name: 'Simultaneous equations',                area: 'alg',   file: 'booklets/05-simultaneous-equations.js',        pdf: 'pdfs/0606-05-simultaneous-equations.pdf' },
  { id: '06',  num: '6',   name: 'Logarithmic and exponential functions', area: 'alg',   file: 'booklets/06-logarithms.js',                    pdf: 'pdfs/0606-06-logarithms.pdf' },
  { id: '07',  num: '7',   name: 'Straight-line graphs',                  area: 'coord', file: 'booklets/07-straight-line-graphs.js', pdf: 'pdfs/0606-07-straight-line-graphs.pdf' },
  { id: '08',  num: '8',   name: 'Coordinate geometry of the circle',     area: 'coord', file: 'booklets/08-circles.js', pdf: 'pdfs/0606-08-circles.pdf' },
  { id: '09',  num: '9',   name: 'Circular measure',                      area: 'trig',  file: 'booklets/09-circular-measure.js', pdf: 'pdfs/0606-09-circular-measure.pdf' },
  { id: '10',  num: '10',  name: 'Trigonometry',                          area: 'trig',  file: 'booklets/10-trigonometry.js', pdf: 'pdfs/0606-10-trigonometry.pdf' },
  { id: '11',  num: '11',  name: 'Permutations and combinations',         area: 'disc',  file: 'booklets/11-permutations-combinations.js', pdf: 'pdfs/0606-11-permutations-combinations.pdf' },
  { id: '12',  num: '12',  name: 'Series',                                area: 'disc',  file: 'booklets/12-series.js', pdf: 'pdfs/0606-12-series.pdf' },
  { id: '13',  num: '13',  name: 'Vectors in two dimensions',             area: 'disc',  file: 'booklets/13-vectors.js', pdf: 'pdfs/0606-13-vectors.pdf' },
  { id: '14a', num: '14a', name: 'Differentiation',                       area: 'calc',  file: 'booklets/14a-differentiation.js', pdf: 'pdfs/0606-14a-differentiation.pdf' },
  { id: '14b', num: '14b', name: 'Applications of differentiation',       area: 'calc',  file: 'booklets/14b-applications-differentiation.js', pdf: 'pdfs/0606-14b-applications-differentiation.pdf' },
  { id: '14c', num: '14c', name: 'Integration',                           area: 'calc',  file: 'booklets/14c-integration.js', pdf: 'pdfs/0606-14c-integration.pdf' },
  { id: '14d', num: '14d', name: 'Kinematics',                            area: 'calc',  file: 'booklets/14d-kinematics.js', pdf: 'pdfs/0606-14d-kinematics.pdf' }
];

/* Foundations: IGCSE skills the topics build on. Shown as their own group on the hub and not counted in overall progress.
   Built by tools/foundations/build.py. */
const FOUNDATION_AREA = { name: 'Foundations', color: '#4b5563', tint: '#e5e7eb' };

const FOUNDATIONS = [
  { id: 'F1', num: 'F1', name: 'Algebraic manipulation', file: 'booklets/F1-algebraic-manipulation.js', pdf: 'pdfs/0606-F1-algebraic-manipulation.pdf' },
  { id: 'F2', num: 'F2', name: 'Indices and surds', file: 'booklets/F2-indices-and-surds.js', pdf: 'pdfs/0606-F2-indices-and-surds.pdf' },
  { id: 'F3', num: 'F3', name: 'Linear equations and inequalities', file: 'booklets/F3-linear-equations-inequalities.js', pdf: 'pdfs/0606-F3-linear-equations-inequalities.pdf' },
  { id: 'F4', num: 'F4', name: 'Quadratic equations', file: 'booklets/F4-quadratic-equations.js', pdf: 'pdfs/0606-F4-quadratic-equations.pdf' },
  { id: 'F5', num: 'F5', name: 'Coordinate basics', file: 'booklets/F5-coordinate-basics.js', pdf: 'pdfs/0606-F5-coordinate-basics.pdf' },
  { id: 'F6', num: 'F6', name: 'Trigonometry basics', file: 'booklets/F6-trigonometry-basics.js', pdf: 'pdfs/0606-F6-trigonometry-basics.pdf' },
  { id: 'F7', num: 'F7', name: 'Mensuration', file: 'booklets/F7-mensuration.js', pdf: 'pdfs/0606-F7-mensuration.pdf' }
];
