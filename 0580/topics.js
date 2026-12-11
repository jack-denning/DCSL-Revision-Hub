/* Cambridge IGCSE Mathematics 0580 (Extended): the booklets shown on this course's hub.
   Progress keys start with "0580-", so the 0606 and AA SL hubs' Reset buttons never touch them.
   One row per department 0580 Extended revision booklet (Topics 1–32), matching the PDFs students already have.
   refs = syllabus sections (0580 syllabus 2025–2027), as listed on each booklet's front page.
   A booklet appears once its "file" is filled in. To add one: write its spec in 0580/tools/specs_*.py,
   run python3 0580/tools/build.py and node 0580/tools/test.js, then set "file" to the "js" path below. */
const SITE_VERSION = '2026-12-11c';
const STORE = '0580-';
const COURSE_SHORT = '0580';

const AREAS = {
  num:   { name: 'Number',                                     color: '#1f5fa8', tint: '#dbe8f6' },
  alg:   { name: 'Algebra',                                    color: '#0b7568', tint: '#d4efe9' },
  gra:   { name: 'Graphs and functions',                       color: '#5b6b12', tint: '#ebf0d3' },
  geo:   { name: 'Geometry and mensuration',                   color: '#ad520a', tint: '#fbe5d1' },
  trig:  { name: 'Trigonometry, transformations and vectors',  color: '#a8294f', tint: '#f8dce5' },
  stat:  { name: 'Probability and statistics',                 color: '#6a3fb5', tint: '#e8dff8' }
};

const TOPICS = [
  { id: '1', num: '1', name: 'Types of number and sets', area: 'num', refs: 'E1.1, E1.2', file: 'booklets/01-types-of-number-and-sets.js', pdf: 'pdfs/0580-01-types-of-number-and-sets.pdf', js: 'booklets/01-types-of-number-and-sets.js' },
  { id: '2', num: '2', name: 'Powers, indices and standard form', area: 'num', refs: 'E1.3, E1.7, E1.8, E2.4', file: 'booklets/02-powers-indices-and-standard-form.js', pdf: 'pdfs/0580-02-powers-indices-and-standard-form.pdf', js: 'booklets/02-powers-indices-and-standard-form.js' },
  { id: '3', num: '3', name: 'Fractions, decimals and ordering', area: 'num', refs: 'E1.4, E1.5, E1.6', file: 'booklets/03-fractions-decimals-and-ordering.js', pdf: 'pdfs/0580-03-fractions-decimals-and-ordering.pdf', js: 'booklets/03-fractions-decimals-and-ordering.js' },
  { id: '4', num: '4', name: 'Estimation and limits of accuracy', area: 'num', refs: 'E1.9, E1.10, E1.14', file: 'booklets/04-estimation-and-limits-of-accuracy.js', pdf: 'pdfs/0580-04-estimation-and-limits-of-accuracy.pdf', js: 'booklets/04-estimation-and-limits-of-accuracy.js' },
  { id: '5', num: '5', name: 'Ratio, rates, time and money', area: 'num', refs: 'E1.11, E1.12, E1.15, E1.16', file: 'booklets/05-ratio-rates-time-and-money.js', pdf: 'pdfs/0580-05-ratio-rates-time-and-money.pdf', js: 'booklets/05-ratio-rates-time-and-money.js' },
  { id: '6', num: '6', name: 'Percentages and exponential growth', area: 'num', refs: 'E1.13, E1.17', file: 'booklets/06-percentages-and-exponential-growth.js', pdf: 'pdfs/0580-06-percentages-and-exponential-growth.pdf', js: 'booklets/06-percentages-and-exponential-growth.js' },
  { id: '7', num: '7', name: 'Surds', area: 'num', refs: 'E1.18', file: 'booklets/07-surds.js', pdf: 'pdfs/0580-07-surds.pdf', js: 'booklets/07-surds.js' },
  { id: '8', num: '8', name: 'Algebraic manipulation', area: 'alg', refs: 'E2.1, E2.2, E2.3', file: 'booklets/08-algebraic-manipulation.js', pdf: 'pdfs/0580-08-algebraic-manipulation.pdf', js: 'booklets/08-algebraic-manipulation.js' },
  { id: '9', num: '9', name: 'Linear equations and formulas', area: 'alg', refs: 'E2.5', file: 'booklets/09-linear-equations-and-formulas.js', pdf: 'pdfs/0580-09-linear-equations-and-formulas.pdf', js: 'booklets/09-linear-equations-and-formulas.js' },
  { id: '10', num: '10', name: 'Quadratic equations', area: 'alg', refs: 'E2.5', file: 'booklets/10-quadratic-equations.js', pdf: 'pdfs/0580-10-quadratic-equations.pdf', js: 'booklets/10-quadratic-equations.js' },
  { id: '11', num: '11', name: 'Inequalities', area: 'alg', refs: 'E2.6', file: 'booklets/11-inequalities.js', pdf: 'pdfs/0580-11-inequalities.pdf', js: 'booklets/11-inequalities.js' },
  { id: '12', num: '12', name: 'Sequences', area: 'alg', refs: 'E2.7', file: 'booklets/12-sequences.js', pdf: 'pdfs/0580-12-sequences.pdf', js: 'booklets/12-sequences.js' },
  { id: '13', num: '13', name: 'Proportion', area: 'alg', refs: 'E2.8', file: 'booklets/13-proportion.js', pdf: 'pdfs/0580-13-proportion.pdf', js: 'booklets/13-proportion.js' },
  { id: '14', num: '14', name: 'Graphs in practical situations', area: 'gra', refs: 'E2.9', file: 'booklets/14-graphs-in-practical-situations.js', pdf: 'pdfs/0580-14-graphs-in-practical-situations.pdf', js: 'booklets/14-graphs-in-practical-situations.js' },
  { id: '15', num: '15', name: 'Graphs of functions', area: 'gra', refs: 'E2.10, E2.11', file: 'booklets/15-graphs-of-functions.js', pdf: 'pdfs/0580-15-graphs-of-functions.pdf', js: 'booklets/15-graphs-of-functions.js' },
  { id: '16', num: '16', name: 'Differentiation', area: 'gra', refs: 'E2.12', file: 'booklets/16-differentiation.js', pdf: 'pdfs/0580-16-differentiation.pdf', js: 'booklets/16-differentiation.js' },
  { id: '17', num: '17', name: 'Functions', area: 'gra', refs: 'E2.13', file: 'booklets/17-functions.js', pdf: 'pdfs/0580-17-functions.pdf', js: 'booklets/17-functions.js' },
  { id: '18', num: '18', name: 'Coordinate geometry', area: 'gra', refs: 'E3.1–E3.7', file: 'booklets/18-coordinate-geometry.js', pdf: 'pdfs/0580-18-coordinate-geometry.pdf', js: 'booklets/18-coordinate-geometry.js' },
  { id: '19', num: '19', name: 'Geometrical terms, constructions and bearings', area: 'geo', refs: 'E4.1, E4.2, E4.3, E4.5', file: 'booklets/19-geometrical-terms-constructions-and-bearings.js', pdf: 'pdfs/0580-19-geometrical-terms-constructions-and-bearings.pdf', js: 'booklets/19-geometrical-terms-constructions-and-bearings.js' },
  { id: '20', num: '20', name: 'Similarity', area: 'geo', refs: 'E4.4', file: 'booklets/20-similarity.js', pdf: 'pdfs/0580-20-similarity.pdf', js: 'booklets/20-similarity.js' },
  { id: '21', num: '21', name: 'Angles and polygons', area: 'geo', refs: 'E4.6', file: 'booklets/21-angles-and-polygons.js', pdf: 'pdfs/0580-21-angles-and-polygons.pdf', js: 'booklets/21-angles-and-polygons.js' },
  { id: '22', num: '22', name: 'Circle theorems', area: 'geo', refs: 'E4.7, E4.8', file: 'booklets/22-circle-theorems.js', pdf: 'pdfs/0580-22-circle-theorems.pdf', js: 'booklets/22-circle-theorems.js' },
  { id: '23', num: '23', name: 'Area, perimeter and circles', area: 'geo', refs: 'E5.1, E5.2, E5.3, E5.5', file: 'booklets/23-area-perimeter-and-circles.js', pdf: 'pdfs/0580-23-area-perimeter-and-circles.pdf', js: 'booklets/23-area-perimeter-and-circles.js' },
  { id: '24', num: '24', name: 'Surface area and volume', area: 'geo', refs: 'E5.4, E5.5', file: 'booklets/24-surface-area-and-volume.js', pdf: 'pdfs/0580-24-surface-area-and-volume.pdf', js: 'booklets/24-surface-area-and-volume.js' },
  { id: '25', num: '25', name: 'Pythagoras and right-angled trigonometry', area: 'trig', refs: 'E6.1, E6.2, E6.3', file: 'booklets/25-pythagoras-and-right-angled-trigonometry.js', pdf: 'pdfs/0580-25-pythagoras-and-right-angled-trigonometry.pdf', js: 'booklets/25-pythagoras-and-right-angled-trigonometry.js' },
  { id: '26', num: '26', name: 'Trigonometric graphs, sine and cosine rules', area: 'trig', refs: 'E6.4, E6.5', file: 'booklets/26-trigonometric-graphs-sine-and-cosine-rules.js', pdf: 'pdfs/0580-26-trigonometric-graphs-sine-and-cosine-rules.pdf', js: 'booklets/26-trigonometric-graphs-sine-and-cosine-rules.js' },
  { id: '27', num: '27', name: 'Pythagoras and trigonometry in 3D', area: 'trig', refs: 'E6.6', file: 'booklets/27-pythagoras-and-trigonometry-in-3d.js', pdf: 'pdfs/0580-27-pythagoras-and-trigonometry-in-3d.pdf', js: 'booklets/27-pythagoras-and-trigonometry-in-3d.js' },
  { id: '28', num: '28', name: 'Transformations', area: 'trig', refs: 'E7.1', file: 'booklets/28-transformations.js', pdf: 'pdfs/0580-28-transformations.pdf', js: 'booklets/28-transformations.js' },
  { id: '29', num: '29', name: 'Vectors', area: 'trig', refs: 'E7.2, E7.3, E7.4', file: 'booklets/29-vectors.js', pdf: 'pdfs/0580-29-vectors.pdf', js: 'booklets/29-vectors.js' },
  { id: '30', num: '30', name: 'Probability', area: 'stat', refs: 'E8.1–E8.4', file: 'booklets/30-probability.js', pdf: 'pdfs/0580-30-probability.pdf', js: 'booklets/30-probability.js' },
  { id: '31', num: '31', name: 'Averages, charts and scatter diagrams', area: 'stat', refs: 'E9.1–E9.5', file: 'booklets/31-averages-charts-and-scatter-diagrams.js', pdf: 'pdfs/0580-31-averages-charts-and-scatter-diagrams.pdf', js: 'booklets/31-averages-charts-and-scatter-diagrams.js' },
  { id: '32', num: '32', name: 'Cumulative frequency and histograms', area: 'stat', refs: 'E9.6, E9.7', file: 'booklets/32-cumulative-frequency-and-histograms.js', pdf: 'pdfs/0580-32-cumulative-frequency-and-histograms.pdf', js: 'booklets/32-cumulative-frequency-and-histograms.js' }
];

/* Foundations: Year 9 skills that 0580 builds on. Short booklets, each with its own PDF. */
const FOUNDATION_AREA = { name: 'Foundations', color: '#4b5563', tint: '#e5e7eb' };

const FOUNDATIONS = [
  { id: 'F1', num: 'F1', name: 'Number skills', file: 'booklets/F1-number-skills.js', pdf: 'pdfs/0580-F1-number-skills.pdf' },
  { id: 'F2', num: 'F2', name: 'Fractions, decimals and percentages', file: 'booklets/F2-fractions-decimals-and-percentages.js', pdf: 'pdfs/0580-F2-fractions-decimals-and-percentages.pdf' },
  { id: 'F3', num: 'F3', name: 'Algebra basics', file: 'booklets/F3-algebra-basics.js', pdf: 'pdfs/0580-F3-algebra-basics.pdf' },
  { id: 'F4', num: 'F4', name: 'Solving simple equations', file: 'booklets/F4-solving-simple-equations.js', pdf: 'pdfs/0580-F4-solving-simple-equations.pdf' },
  { id: 'F5', num: 'F5', name: 'Coordinates and straight-line graphs', file: 'booklets/F5-coordinates-and-straight-line-graphs.js', pdf: 'pdfs/0580-F5-coordinates-and-straight-line-graphs.pdf' },
  { id: 'F6', num: 'F6', name: 'Angles, area and perimeter', file: 'booklets/F6-angles-area-and-perimeter.js', pdf: 'pdfs/0580-F6-angles-area-and-perimeter.pdf' },
  { id: 'F7', num: 'F7', name: 'Data and probability basics', file: 'booklets/F7-data-and-probability-basics.js', pdf: 'pdfs/0580-F7-data-and-probability-basics.pdf' }
];
