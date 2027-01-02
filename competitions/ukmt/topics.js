/* UKMT challenges: the skill topics and the problem-solving toolkit shown on this hub.
   Progress keys start with "ukmt-", so no other hub's Reset button touches them.
   A booklet appears once its "file" is filled in: python3 competitions/ukmt/tools/build.py does that. */
const SITE_VERSION = '2027-01-02b';
const STORE = 'ukmt-';
const COURSE_SHORT = 'UKMT';

const AREAS = {
  num: { name: 'Number',             color: '#1f5fa8', tint: '#dbe8f6' },
  alg: { name: 'Algebra',            color: '#0b7568', tint: '#d4efe9' },
  geo: { name: 'Geometry',           color: '#ad520a', tint: '#fbe5d1' },
  cnt: { name: 'Counting and logic', color: '#6a3fb5', tint: '#e8dff8' }
};

const TOPICS = [
  { id: '1', num: '1', name: 'Smart arithmetic', area: 'num', file: 'booklets/01-smart-arithmetic.js', pdf: 'pdfs/ukmt-01-smart-arithmetic.pdf' },
  { id: '2', num: '2', name: 'Fractions and decimals', area: 'num', file: 'booklets/02-fractions-and-decimals.js', pdf: 'pdfs/ukmt-02-fractions-and-decimals.pdf' },
  { id: '3', num: '3', name: 'Percentages, ratio and rates', area: 'num', file: 'booklets/03-percentages-ratio-and-rates.js', pdf: 'pdfs/ukmt-03-percentages-ratio-and-rates.pdf' },
  { id: '4', num: '4', name: 'Factors, primes and remainders', area: 'num', file: 'booklets/04-factors-primes-and-remainders.js', pdf: 'pdfs/ukmt-04-factors-primes-and-remainders.pdf' },
  { id: '5', num: '5', name: 'Powers and roots', area: 'num', file: 'booklets/05-powers-and-roots.js', pdf: 'pdfs/ukmt-05-powers-and-roots.pdf' },
  { id: '6', num: '6', name: 'Setting up equations', area: 'alg', file: 'booklets/06-setting-up-equations.js', pdf: 'pdfs/ukmt-06-setting-up-equations.pdf' },
  { id: '7', num: '7', name: 'Algebraic shortcuts', area: 'alg', file: 'booklets/07-algebraic-shortcuts.js', pdf: 'pdfs/ukmt-07-algebraic-shortcuts.pdf' },
  { id: '8', num: '8', name: 'Whole-number solutions', area: 'alg', file: 'booklets/08-whole-number-solutions.js', pdf: 'pdfs/ukmt-08-whole-number-solutions.pdf' },
  { id: '9', num: '9', name: 'Averages', area: 'alg', file: 'booklets/09-averages.js', pdf: 'pdfs/ukmt-09-averages.pdf' },
  { id: '10', num: '10', name: 'Angles and polygons', area: 'geo', file: 'booklets/10-angles-and-polygons.js', pdf: 'pdfs/ukmt-10-angles-and-polygons.pdf' },
  { id: '11', num: '11', name: 'Area', area: 'geo', file: 'booklets/11-area.js', pdf: 'pdfs/ukmt-11-area.pdf' },
  { id: '12', num: '12', name: 'Pythagoras and lengths', area: 'geo', file: 'booklets/12-pythagoras-and-lengths.js', pdf: 'pdfs/ukmt-12-pythagoras-and-lengths.pdf' },
  { id: '13', num: '13', name: 'Circles', area: 'geo', file: 'booklets/13-circles.js', pdf: 'pdfs/ukmt-13-circles.pdf' },
  { id: '14', num: '14', name: 'Coordinates and reflections', area: 'geo', file: 'booklets/14-coordinates-and-reflections.js', pdf: 'pdfs/ukmt-14-coordinates-and-reflections.pdf' },
  { id: '15', num: '15', name: 'Counting, patterns and probability', area: 'cnt', file: 'booklets/15-counting-patterns-and-probability.js', pdf: 'pdfs/ukmt-15-counting-patterns-and-probability.pdf' },
  { id: '16', num: '16', name: 'Logic and number puzzles', area: 'cnt', file: 'booklets/16-logic-and-number-puzzles.js', pdf: 'pdfs/ukmt-16-logic-and-number-puzzles.pdf' }
];

/* Problem-solving toolkit: ways to get started when a question doesn't say what maths to use. */
const FOUNDATION_AREA = { name: 'Problem-solving toolkit', color: '#4b5563', tint: '#e5e7eb' };

const FOUNDATIONS = [
  { id: 'T1', num: 'T1', name: 'Name the unknown', file: 'booklets/T1-name-the-unknown.js', pdf: 'pdfs/ukmt-t1-name-the-unknown.pdf' },
  { id: 'T2', num: 'T2', name: 'Add a line or cut up the diagram', file: 'booklets/T2-add-a-line.js', pdf: 'pdfs/ukmt-t2-add-a-line.pdf' },
  { id: 'T3', num: 'T3', name: 'Spot the structure', file: 'booklets/T3-spot-the-structure.js', pdf: 'pdfs/ukmt-t3-spot-the-structure.pdf' },
  { id: 'T4', num: 'T4', name: 'List cases systematically', file: 'booklets/T4-list-cases-systematically.js', pdf: 'pdfs/ukmt-t4-list-cases-systematically.pdf' },
  { id: 'T5', num: 'T5', name: 'Multiples, last digits and factor pairs', file: 'booklets/T5-multiples-last-digits-and-factor-pairs.js', pdf: 'pdfs/ukmt-t5-multiples-last-digits-and-factor-pairs.pdf' },
  { id: 'T6', num: 'T6', name: 'Find the total without finding each part', file: 'booklets/T6-find-the-total.js', pdf: 'pdfs/ukmt-t6-find-the-total.pdf' },
  { id: 'T7', num: 'T7', name: 'Use the options or work backwards', file: 'booklets/T7-use-the-options-or-work-backwards.js', pdf: 'pdfs/ukmt-t7-use-the-options-or-work-backwards.pdf' },
  { id: 'T8', num: 'T8', name: 'Test an example or special case', file: 'booklets/T8-test-an-example.js', pdf: 'pdfs/ukmt-t8-test-an-example.pdf' }
];
