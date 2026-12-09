"""Writes 0580/diagnostic/skill-map.json: the 0580 Extended skill map.
Foundations are the Year 9 booklets F1-F7 (topic 'F'); every other skill is one booklet section
(id = 'booklet.section', as in sections.json and paper-tags.json), with a few small sections merged into a
neighbour (see MERGE in 0580/diagnostic/skills.py). 'needs' = direct prerequisites.
Common errors are copied from common-errors.json. Run: python3 0580/tools/make_skill_map.py"""
import json, pathlib
D = pathlib.Path(__file__).resolve().parent.parent / 'diagnostic'
CE = json.loads((D / 'common-errors.json').read_text())['sections']

F = [
 ('F1', 'Number skills', 'Negative numbers, order of operations, rounding, factors, multiples and primes', []),
 ('F2', 'Fractions, decimals and percentages', 'Calculating with fractions, converting, percentages of amounts', []),
 ('F3', 'Algebra basics', 'Simplifying, substituting, expanding and factorising single brackets, simple index laws', []),
 ('F4', 'Solving simple equations', 'One- and two-step equations, unknowns on both sides, forming equations', []),
 ('F5', 'Coordinates and straight-line graphs', 'Coordinates and midpoints, plotting lines, gradient and y = mx + c', []),
 ('F6', 'Angles, area and perimeter', 'Angle facts, area and perimeter of simple shapes, circles', []),
 ('F7', 'Data and probability basics', 'Mean, median, mode and range, frequency tables, simple probability', []),
]
S = [
 # topic, id, name, covers, needs
 ('1', '1.types', 'Types of number', 'Primes, prime factors, HCF and LCM, rational and irrational numbers', ['F1']),
 ('1', '1.sets', 'Sets and Venn diagrams', 'Set notation, Venn diagrams with two or three sets, n(A), complements', ['F1', 'F7']),
 ('2', '2.rules', 'Powers and rules of indices', 'Powers and roots, negative and fractional indices with numbers', ['F1', 'F3']),
 ('2', '2.algebra', 'Indices in algebra', 'Index laws with letters, and solving equations with indices', ['2.rules']),
 ('2', '2.standard', 'Standard form', 'Writing and calculating in standard form', ['2.rules']),
 ('3', '3.fractions', 'Fractions and the four operations', 'Calculating with fractions and mixed numbers, ordering, order of operations', ['F2']),
 ('3', '3.recurring', 'Recurring decimals', 'Writing a recurring decimal as a fraction', ['F2', 'F4']),
 ('4', '4.calculator', 'Rounding and using a calculator', 'Decimal places and significant figures, estimating, calculator work', ['F1']),
 ('4', '4.bounds', 'Upper and lower bounds', 'Bounds of measurements and of calculations', ['4.calculator']),
 ('5', '5.ratio', 'Ratio', 'Simplifying, sharing in a ratio, ratio and fractions', ['F2']),
 ('5', '5.rates', 'Rates, time and money', 'Speed, density, unit conversion, currency and time', ['F2']),
 ('6', '6.change', 'Percentage change', 'Increase and decrease by a percentage, percentage change', ['F2']),
 ('6', '6.reverse', 'Reverse percentages', 'Finding the original amount', ['6.change']),
 ('6', '6.interest', 'Simple and compound interest', 'Simple and compound interest, finding the rate', ['6.change', '2.rules']),
 ('6', '6.growth', 'Exponential growth and decay', 'Growth and decay with a multiplier', ['6.interest']),
 ('7', '7.simplify', 'Simplifying surds', 'Simplifying, adding and expanding brackets with surds', ['2.rules']),
 ('7', '7.rationalise', 'Rationalising the denominator', 'Rationalising simple and conjugate denominators', ['7.simplify']),
 ('8', '8.substitution', 'Substitution and simplifying', 'Substituting into expressions and collecting like terms', ['F3']),
 ('8', '8.expanding', 'Expanding brackets', 'Expanding two and three brackets', ['F3']),
 ('8', '8.factorising', 'Factorising', 'Common factors, grouping, difference of two squares, quadratics', ['8.expanding']),
 ('8', '8.fractions', 'Algebraic fractions', 'Simplifying, adding and multiplying algebraic fractions', ['8.factorising', '3.fractions']),
 ('9', '9.linear', 'Linear equations', 'Solving linear equations with brackets and on both sides', ['F4']),
 ('9', '9.fractional', 'Equations with fractions', 'Linear equations with fractions', ['9.linear', '3.fractions']),
 ('9', '9.simultaneous', 'Simultaneous equations', 'Two linear equations, by elimination or substitution', ['9.linear']),
 ('9', '9.subject', 'Changing the subject', 'Rearranging formulas, including powers and the subject twice', ['9.linear']),
 ('10', '10.factorising', 'Solving quadratics by factorising', 'Solving quadratic equations by factorising', ['8.factorising', 'F4']),
 ('10', '10.square', 'Completing the square', 'Writing in completed square form and solving', ['8.expanding']),
 ('10', '10.formula', 'The quadratic formula', 'Solving with the formula, exact or to 2 d.p.', ['10.factorising', '7.simplify']),
 ('10', '10.forming', 'Forming quadratic equations', 'Forming and solving a quadratic from a problem', ['10.factorising']),
 ('10', '10.nonlinear', 'Linear and non-linear simultaneous equations', 'A line and a curve', ['10.factorising', '9.simultaneous']),
 ('11', '11.numberline', 'Number lines and integer values', 'Showing inequalities, listing integers', ['F4']),
 ('11', '11.solving', 'Solving inequalities', 'Solving linear inequalities', ['9.linear', '11.numberline']),
 ('11', '11.regions', 'Regions', 'Inequalities that describe a region on a graph', ['11.solving', '18.equations']),
 ('12', '12.linear', 'Linear sequences', 'Continuing sequences and the nth term of linear sequences', ['F4']),
 ('12', '12.nonlinear', 'Quadratic, cubic and geometric sequences', 'nth terms of non-linear sequences', ['12.linear', '2.rules']),
 ('13', '13.direct', 'Direct and inverse proportion', 'y ∝ xⁿ and y ∝ 1/xⁿ: finding k and using it', ['F4', '2.rules']),
 ('14', '14.speed', 'Distance–time and speed–time graphs', 'Reading the graphs, acceleration, distance as area, gradient of a curve', ['5.rates', 'F6']),
 ('15', '15.tables', 'Tables of values and graphical solutions', 'Completing tables, solving equations with a graph', ['F5']),
 ('15', '15.sketching', 'Sketching curves', 'Shapes of quadratic, cubic, reciprocal and exponential graphs; intercepts', ['15.tables', '10.factorising']),
 ('16', '16.differentiating', 'Differentiating', 'Differentiating sums of powers of x', ['2.algebra']),
 ('16', '16.tangents', 'Gradients and tangents', 'Gradient of a curve at a point; the tangent', ['16.differentiating', '18.equations']),
 ('16', '16.turning', 'Turning points', 'Finding turning points and their nature', ['16.differentiating', '10.factorising']),
 ('17', '17.notation', 'Function notation', 'Evaluating functions, domain and range', ['F3']),
 ('17', '17.inverse', 'Inverse functions', 'Finding f⁻¹(x)', ['17.notation', '9.subject']),
 ('17', '17.composite', 'Composite functions', 'fg(x) and solving equations with functions', ['17.notation', '8.expanding']),
 ('18', '18.gradient', 'Gradient, length and midpoint', 'Gradient, length and midpoint of a line segment', ['F5', '25.pythagoras']),
 ('18', '18.equations', 'Equations of lines', 'y = mx + c through given points', ['18.gradient']),
 ('18', '18.perpendicular', 'Parallel and perpendicular lines', 'Parallel and perpendicular lines, perpendicular bisectors', ['18.equations']),
 ('19', '19.symmetry', 'Geometrical terms and symmetry', 'Vocabulary, line and rotational symmetry, symmetry of solids', ['F6']),
 ('19', '19.bearings', 'Scale drawings, bearings and constructions', 'Bearings, back bearings, scales and constructions', ['F6']),
 ('20', '20.similar', 'Similar shapes', 'Lengths in similar shapes', ['5.ratio']),
 ('20', '20.areavolume', 'Area and volume of similar shapes', 'Area and volume scale factors', ['20.similar', '2.rules']),
 ('21', '21.facts', 'Angle facts and parallel lines', 'Angles on lines, in triangles and with parallel lines', ['F6']),
 ('21', '21.polygons', 'Polygons', 'Interior and exterior angles of polygons', ['21.facts']),
 ('22', '22.angles', 'Angles in circles', 'Circle theorems about angles', ['21.facts']),
 ('22', '22.chords', 'Chords and tangents', 'Tangent and chord theorems, the alternate segment theorem', ['22.angles']),
 ('23', '23.units', 'Units', 'Converting units of length, area and volume', ['F2']),
 ('23', '23.area', 'Area and perimeter', 'Triangles, trapezia, parallelograms and compound shapes', ['F6']),
 ('23', '23.circles', 'Circles, arcs and sectors', 'Circumference, area, arc length and sector area', ['F6', '3.fractions']),
 ('24', '24.prisms', 'Prisms and cylinders', 'Volume and surface area of prisms and cylinders', ['23.area']),
 ('24', '24.cones', 'Pyramids, cones and spheres', 'Volume and surface area of pyramids, cones and spheres', ['24.prisms']),
 ('24', '24.compound', 'Compound solids and frustums', 'Solids made from more than one shape', ['24.cones']),
 ('25', '25.pythagoras', "Pythagoras' theorem", 'Finding a side of a right-angled triangle', ['F6']),
 ('25', '25.sohcahtoa', 'Sine, cosine and tangent', 'Sides and angles in right-angled triangles', ['25.pythagoras']),
 ('25', '25.exact', 'Exact trig values', 'sin, cos and tan of 0°, 30°, 45°, 60° and 90°', ['25.sohcahtoa', '7.simplify']),
 ('25', '25.problems', 'Trigonometry problems', 'Elevation, depression, bearings and multi-step problems', ['25.sohcahtoa', '19.bearings']),
 ('26', '26.graphs', 'Trig graphs and equations', 'Graphs of sin, cos and tan; solving equations from 0° to 360°', ['25.exact']),
 ('26', '26.sine', 'The sine rule', 'Sides and angles with the sine rule', ['25.sohcahtoa']),
 ('26', '26.cosine', 'The cosine rule and area', 'The cosine rule and ½ab sin C', ['25.sohcahtoa']),
 ('27', '27.lengths', 'Lengths in 3D', 'Pythagoras in cuboids, prisms and pyramids', ['25.pythagoras']),
 ('27', '27.angles', 'Angles in 3D', 'The angle between a line and a plane', ['27.lengths', '25.sohcahtoa']),
 ('28', '28.images', 'Images of points and shapes', 'Reflections, rotations, translations and enlargements', ['F5']),
 ('28', '28.describing', 'Describing transformations', 'Describing a single transformation fully', ['28.images']),
 ('29', '29.column', 'Column and position vectors', 'Adding, multiplying, magnitude, position vectors', ['F5', '25.pythagoras']),
 ('29', '29.geometry', 'Vector geometry', 'Vector paths in shapes, ratios, parallel vectors', ['29.column', '5.ratio']),
 ('30', '30.single', 'Single events and expected frequency', 'Probability of one event, relative and expected frequency', ['F7']),
 ('30', '30.combined', 'Combined events', 'Tree diagrams and sample spaces, with and without replacement', ['30.single', '3.fractions']),
 ('30', '30.conditional', 'Conditional probability', 'Probability given a condition, from tables, Venn and tree diagrams', ['30.combined', '1.sets']),
 ('31', '31.averages', 'Averages and spread', 'Averages from lists and frequency tables, estimated mean of grouped data', ['F7']),
 ('31', '31.scatter', 'Charts and scatter diagrams', 'Reading charts, correlation and lines of best fit', ['F7']),
 ('32', '32.cumulative', 'Cumulative frequency', 'Median, quartiles and percentiles from cumulative frequency', ['31.averages']),
 ('32', '32.histograms', 'Histograms', 'Frequency density and unequal class widths', ['31.averages']),
]
skills = []
for i, n, c, nd in F:
    skills.append({'id': i, 'topic': 'F', 'name': n, 'covers': c, 'needs': nd, 'errors': []})
for t, i, n, c, nd in S:
    skills.append({'id': i, 'topic': t, 'name': n, 'covers': c, 'needs': nd, 'errors': CE.get(i, [])[:2]})
out = {'about': "How 0580 Extended skills build on each other. Foundations (topic 'F') are the Year 9 booklets F1-F7. Every other skill is one booklet section, id 'booklet.section'. 'needs' lists direct prerequisites only. 'errors' are common mistakes from the Cambridge examiner reports (our own words). Generated by 0580/tools/make_skill_map.py.",
       'skills': skills}
(D / 'skill-map.json').write_text(json.dumps(out, indent=1, ensure_ascii=False) + '\n')
print(len(skills), 'skills')
