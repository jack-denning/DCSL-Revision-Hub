/* IB Mathematics: Analysis and Approaches SL: the booklets shown on this course's hub.
   Test area: not linked from the 0606 hub. Progress keys start with "aasl-".
   refs = syllabus sections (AA guide, first assessment 2021); units = department SoW units where it is taught.
   To add a booklet: put its file in aa-sl/booklets/ and its PDF in aa-sl/pdfs/, then fill in "file" and "pdf". */
const SITE_VERSION = '2026-12-08a';
const STORE = 'aasl-';

const AREAS = {
  num:   { name: 'Number and algebra',          color: '#1f5fa8', tint: '#dbe8f6' },
  fun:   { name: 'Functions',                   color: '#0b7568', tint: '#d4efe9' },
  geo:   { name: 'Geometry and trigonometry',   color: '#ad520a', tint: '#fbe5d1' },
  stat:  { name: 'Statistics and probability',  color: '#6a3fb5', tint: '#e8dff8' },
  calc:  { name: 'Calculus',                    color: '#a8294f', tint: '#f8dce5' }
};

const TOPICS = [
  { id: '1A', num: '1A', name: 'Arithmetic sequences and series',            area: 'num',  refs: 'SL 1.2',                 units: [1] },
  { id: '1B', num: '1B', name: 'Geometric sequences and series',             area: 'num',  refs: 'SL 1.3, 1.8',            units: [1] },
  { id: '1C', num: '1C', name: 'Financial applications',                     area: 'num',  refs: 'SL 1.4',                 units: [1] },
  { id: '1D', num: '1D', name: 'Exponents and logarithms',                   area: 'num',  refs: 'SL 1.1, 1.5, 1.7',       units: [1, 8] },
  { id: '1E', num: '1E', name: 'The binomial theorem',                       area: 'num',  refs: 'SL 1.9',                 units: [8] },
  { id: '1F', num: '1F', name: 'Proof',                                      area: 'num',  refs: 'SL 1.6',                 units: [8] },

  { id: '2A', num: '2A', name: 'Straight lines',                             area: 'fun',  refs: 'SL 2.1',                 units: [2] },
  { id: '2B', num: '2B', name: 'Functions and their graphs',                 area: 'fun',  refs: 'SL 2.2, 2.3, 2.4, 2.10', units: [2, 9] },
  { id: '2C', num: '2C', name: 'Composite and inverse functions',            area: 'fun',  refs: 'SL 2.5',                 units: [2] },
  { id: '2D', num: '2D', name: 'Quadratic functions',                        area: 'fun',  refs: 'SL 2.6, 2.7',            units: [6] },
  { id: '2E', num: '2E', name: 'Transformations of graphs',                  area: 'fun',  refs: 'SL 2.11',                units: [6] },
  { id: '2F', num: '2F', name: 'Rational functions',                         area: 'fun',  refs: 'SL 2.8',                 units: [9] },
  { id: '2G', num: '2G', name: 'Exponential and logarithmic functions',      area: 'fun',  refs: 'SL 2.9',                 units: [8] },

  { id: '3A', num: '3A', name: '3D geometry',                                area: 'geo',  refs: 'SL 3.1',                 units: [3] },
  { id: '3B', num: '3B', name: 'Trigonometry in triangles',                  area: 'geo',  refs: 'SL 3.2, 3.3, 3.5',       units: [3, 10] },
  { id: '3C', num: '3C', name: 'Radians and the unit circle',                area: 'geo',  refs: 'SL 3.4, 3.5',            units: [10] },
  { id: '3D', num: '3D', name: 'Trigonometric identities',                   area: 'geo',  refs: 'SL 3.6',                 units: [10] },
  { id: '3E', num: '3E', name: 'Trigonometric graphs',                       area: 'geo',  refs: 'SL 3.7',                 units: [10] },
  { id: '3F', num: '3F', name: 'Trigonometric equations',                    area: 'geo',  refs: 'SL 3.8',                 units: [10] },

  { id: '4A', num: '4A', name: 'Sampling and summary statistics',            area: 'stat', refs: 'SL 4.1, 4.3',            units: [4] },
  { id: '4B', num: '4B', name: 'Statistical diagrams',                       area: 'stat', refs: 'SL 4.2',                 units: [4] },
  { id: '4C', num: '4C', name: 'Correlation and regression',                 area: 'stat', refs: 'SL 4.4, 4.10',           units: [4] },
  { id: '4D', num: '4D', name: 'Probability',                                area: 'stat', refs: 'SL 4.5, 4.6',            units: [4] },
  { id: '4E', num: '4E', name: 'Conditional probability and independence',   area: 'stat', refs: 'SL 4.11',                units: [4] },
  { id: '4F', num: '4F', name: 'Discrete random variables',                  area: 'stat', refs: 'SL 4.7',                 units: [12] },
  { id: '4G', num: '4G', name: 'The binomial distribution',                  area: 'stat', refs: 'SL 4.8',                 units: [12] },
  { id: '4H', num: '4H', name: 'The normal distribution',                    area: 'stat', refs: 'SL 4.9, 4.12',           units: [12] },

  { id: '5A', num: '5A', name: 'Introduction to differentiation',            area: 'calc', refs: 'SL 5.1, 5.3, 5.4',       units: [5] },
  { id: '5B', num: '5B', name: 'Further differentiation',                    area: 'calc', refs: 'SL 5.6',                 units: [5, 11] },
  { id: '5C', num: '5C', name: 'Stationary points and the second derivative', area: 'calc', refs: 'SL 5.2, 5.7, 5.8',      units: [7] },
  { id: '5D', num: '5D', name: 'Optimisation',                               area: 'calc', refs: 'SL 5.8',                 units: [7] },
  { id: '5E', num: '5E', name: 'Kinematics',                                 area: 'calc', refs: 'SL 5.9',                 units: [7, 11] },
  { id: '5F', num: '5F', name: 'Integration',                                area: 'calc', refs: 'SL 5.5, 5.10',           units: [11] },
  { id: '5G', num: '5G', name: 'Definite integrals and areas',               area: 'calc', refs: 'SL 5.5, 5.11',           units: [11] }
];

/* Foundations: IGCSE skills the course assumes (the guide's prior learning). F1–F7 match the 0606 Foundations; F8–F9 are new. */
const FOUNDATION_AREA = { name: 'Foundations', color: '#4b5563', tint: '#e5e7eb' };

const FOUNDATIONS = [
  { id: 'F1', num: 'F1', name: 'Algebraic manipulation' },
  { id: 'F2', num: 'F2', name: 'Indices and surds' },
  { id: 'F3', num: 'F3', name: 'Linear equations and inequalities' },
  { id: 'F4', num: 'F4', name: 'Quadratic equations' },
  { id: 'F5', num: 'F5', name: 'Coordinate basics' },
  { id: 'F6', num: 'F6', name: 'Trigonometry basics' },
  { id: 'F7', num: 'F7', name: 'Mensuration' },
  { id: 'F8', num: 'F8', name: 'Number skills' },
  { id: 'F9', num: 'F9', name: 'Data and probability basics' }
];
