"""Writes aa-sl/diagnostic/skill-map.json: the AA SL skill map.
Foundations are the bridging booklets B1-B10 (topic 'F'); every other skill is one booklet section
(id = 'booklet.section', as in sections.json and paper-tags.json). 'needs' = direct prerequisites.
Common errors are copied from common-errors.json. Run: python3 aa-sl/tools/make_skill_map.py"""
import json, pathlib
D = pathlib.Path(__file__).resolve().parent.parent / 'diagnostic'
CE = json.loads((D / 'common-errors.json').read_text())['sections']

F = [
 ('B1', 'Number', 'Rounding, significant figures, standard form, absolute value, primes', []),
 ('B2', 'Indices and surds', 'Index laws including negative and fractional indices; simplifying and rationalising surds', []),
 ('B3', 'Algebraic manipulation', 'Expanding, factorising, simplifying and adding algebraic fractions', []),
 ('B4', 'Rearranging and substitution', 'Substituting into formulae and changing the subject', []),
 ('B5', 'Linear equations, inequalities and sets', 'Linear equations and inequalities, simultaneous equations, interval notation', []),
 ('B6', 'Quadratics', 'Factorising, the formula, completing the square, the discriminant, quadratic inequalities', []),
 ('B7', 'Straight lines and coordinates', 'Gradient, equations of lines, parallel and perpendicular lines, intersections', []),
 ('B8', 'Functions and graphs', 'Function notation, domain, composite functions, key graphs and simple transformations', []),
 ('B9', 'Trigonometry and mensuration', 'SOHCAHTOA, sine and cosine rules, bearings, arcs, areas and volumes', []),
 ('B10', 'Data, probability and rates', 'Averages, basic probability, Venn and tree diagrams, ratio and rates', []),
]
S = [
 # topic, id, name, covers, needs
 ('1', '1.exponents', 'Exponents and standard form', 'Laws of exponents with numbers and letters; calculating in standard form', ['B1', 'B2']),
 ('1', '1.logs', 'Laws of logarithms', 'log_a x = b ⇔ aᵇ = x, the three laws, change of base, ln and e', ['1.exponents']),
 ('1', '1.equations', 'Exponential and log equations', 'Solving aˣ = b, equations with logs on both sides, and equations that combine logs', ['1.logs', 'B5']),
 ('2', '2.arithmetic', 'Arithmetic sequences and series', 'uₙ = u₁ + (n − 1)d, Sₙ, finding d, n or u₁ from given terms', ['B5']),
 ('2', '2.geometric', 'Geometric sequences and series', 'uₙ = u₁rⁿ⁻¹, Sₙ, finding r or n', ['1.exponents', 'B5']),
 ('2', '2.infinity', 'Sum to infinity', 'S∞ = u₁/(1 − r) and the condition |r| < 1', ['2.geometric']),
 ('2', '2.finance', 'Financial applications', 'Compound interest, depreciation and the finance solver', ['2.geometric', 'B1']),
 ('3', '3.terms', 'Binomial expansions', 'Expanding (a + b)ⁿ with nCr; finding a given term or coefficient', ['B2', 'B3']),
 ('4', '4.lines', 'Straight lines', 'Gradient-intercept, point-gradient and general forms; parallel and perpendicular lines', ['B7']),
 ('4', '4.functions', 'Domain and range', 'Function notation, domain and range from a formula or a graph', ['B8']),
 ('4', '4.inverse', 'Inverse functions', 'Finding f⁻¹(x), its domain, and the reflection in y = x', ['4.functions', 'B4']),
 ('4', '4.composite', 'Composite functions', 'Forming (f ∘ g)(x) and solving equations with composites', ['4.functions', 'B3']),
 ('5', '5.features', 'Key features using technology', 'Intercepts, turning points, asymptotes and intersections found with the GDC', ['B8']),
 ('5', '5.transformations', 'Transformations of graphs', 'Translations, stretches and reflections: f(x) + b, f(x − a), pf(x), f(qx), −f(x), f(−x)', ['B8']),
 ('6', '6.forms', 'Forms of a quadratic', 'Vertex form, factorised form, axis of symmetry and vertex', ['B6']),
 ('6', '6.equations', 'Quadratic equations and inequalities', 'Solving quadratic equations and inequalities', ['B6', 'B5']),
 ('6', '6.discriminant', 'The discriminant', 'Number of roots; the condition for a line to meet a curve', ['6.equations']),
 ('7', '7.rational', 'Rational functions', 'Reciprocal and (ax + b)/(cx + d) functions: asymptotes and intercepts', ['4.functions', 'B3']),
 ('7', '7.explog', 'Exponential and log graphs', 'Graphs of aˣ, eˣ and ln x: asymptotes, intercepts, and as inverses', ['1.logs', '5.transformations']),
 ('7', '7.solving', 'Solving equations with graphs', 'Solving f(x) = g(x) with a GDC, including exponential and log models', ['7.explog', '1.equations']),
 ('8', '8.distance', '3D distance and midpoint', 'Distance between two points and midpoints in three dimensions', ['B7']),
 ('8', '8.volume', 'Volume and surface area', 'Volume and surface area of pyramids, cones, spheres and combined solids', ['B9']),
 ('8', '8.rightangled', 'Right-angled trig and 3D angles', 'Right-angled triangles, angles of elevation and angles between lines and planes', ['B9']),
 ('9', '9.sine', 'Sine rule', 'The sine rule, including the ambiguous case', ['B9']),
 ('9', '9.cosine', 'Cosine rule and area', 'The cosine rule and ½ab sin C', ['B9']),
 ('9', '9.radians', 'Radians, arcs and sectors', 'Converting to radians; arc length and sector area', ['B9']),
 ('10', '10.unitcircle', 'Unit circle and exact values', 'Exact values of sin, cos and tan in all four quadrants', ['9.radians']),
 ('10', '10.identities', 'Trig identities', 'sin²θ + cos²θ = 1, tan θ = sin θ/cos θ and the double-angle formulae', ['10.unitcircle', 'B3']),
 ('11', '11.graphs', 'Trig graphs', 'Amplitude, period and principal axis of y = a sin(b(x − c)) + d', ['10.unitcircle', '5.transformations']),
 ('11', '11.modelling', 'Trig models', 'Periodic models such as tides and Ferris wheels; solving with a GDC', ['11.graphs']),
 ('11', '11.analytic', 'Solving trig equations', 'Solving trig equations in an interval, including quadratic ones', ['10.identities', '6.equations']),
 ('12', '12.boxplots', 'Quartiles, box plots and outliers', 'Median and quartiles, IQR, the 1.5 × IQR outlier rule, sampling', ['B10']),
 ('12', '12.cumfreq', 'Cumulative frequency', 'Reading medians, quartiles and percentiles from cumulative frequency', ['B10']),
 ('13', '13.averages', 'Averages and spread', 'Mean from frequency tables, standard deviation, effect of changing the data', ['B10']),
 ('13', '13.regression', 'Correlation and regression', 'Pearson r, the regression line of y on x and using it to predict', ['B7', 'B10']),
 ('14', '14.samplespace', 'Sample spaces and Venn diagrams', 'Listing outcomes, Venn diagrams and P(A ∪ B)', ['B10']),
 ('14', '14.combined', 'Combined events', 'Independent and mutually exclusive events, tree diagrams', ['14.samplespace']),
 ('14', '14.conditional', 'Conditional probability', 'P(A | B) from tables, Venn and tree diagrams; testing independence', ['14.combined']),
 ('15', '15.drv', 'Discrete random variables', 'Probability distributions, unknown probabilities, E(X) and fair games', ['14.combined']),
 ('15', '15.binomial', 'The binomial distribution', 'B(n, p): probabilities, mean and variance', ['15.drv']),
 ('16', '16.probabilities', 'Normal probabilities', 'Properties of the normal curve and finding probabilities with the GDC', ['B10']),
 ('16', '16.inverse', 'Inverse normal', 'Finding a value of X from a probability', ['16.probabilities']),
 ('16', '16.unknown', 'Unknown mean or standard deviation', 'Using z-scores to find μ or σ', ['16.inverse', 'B5']),
 ('17', '17.differentiating', 'Differentiating powers', 'The derivative as a gradient; differentiating axⁿ and sums of powers', ['B2']),
 ('17', '17.increasing', 'Increasing and decreasing', "Where f'(x) > 0 or f'(x) < 0", ['17.differentiating', '6.equations']),
 ('17', '17.tangents', 'Tangents and normals', 'Equations of tangents and normals at a point', ['17.differentiating', '4.lines']),
 ('18', '18.standard', 'Standard derivatives', 'Derivatives of eˣ, ln x, sin x and cos x', ['17.differentiating']),
 ('18', '18.chain', 'The chain rule', 'Differentiating composite functions', ['18.standard']),
 ('18', '18.productquotient', 'Product and quotient rules', 'Differentiating products and quotients', ['18.chain']),
 ('18', '18.second', 'The second derivative', "f''(x) and what its sign tells you", ['18.standard']),
 ('19', '19.maxmin', 'Stationary points', 'Finding stationary points and their nature', ['17.increasing', '18.second']),
 ('19', '19.inflexion', 'Points of inflexion and concavity', "f''(x) = 0 with a change of sign; concave up and down", ['18.second']),
 ('19', '19.optimisation', 'Optimisation', 'Setting up a function and finding its maximum or minimum', ['19.maxmin', 'B4']),
 ('20', '20.indefinite', 'Indefinite integrals', 'Integrating powers, eˣ, 1/x, sin and cos; finding the constant', ['17.differentiating']),
 ('20', '20.inspection', 'Integration by inspection', 'Integrating composites such as (ax + b)ⁿ, e^(ax+b) and f\'(x)·g(f(x))', ['20.indefinite', '18.chain']),
 ('20', '20.definite', 'Definite integrals and areas', 'Definite integrals; area under a curve and between curves', ['20.indefinite']),
 ('21', '21.differentiating', 'Velocity and acceleration', 'v = ds/dt and a = dv/dt; when a particle is at rest or changes direction', ['17.differentiating']),
 ('21', '21.integrating', 'Displacement from velocity', 'Integrating v or a, using initial conditions', ['20.indefinite']),
 ('21', '21.distance', 'Distance travelled', '∫|v| dt, compared with displacement', ['20.definite', '21.integrating']),
]
skills = []
for i, n, c, nd in F:
    skills.append({'id': i, 'topic': 'F', 'name': n, 'covers': c, 'needs': nd, 'errors': []})
for t, i, n, c, nd in S:
    skills.append({'id': i, 'topic': t, 'name': n, 'covers': c, 'needs': nd, 'errors': CE.get(i, [])[:2]})
out = {'about': "How AA SL skills build on each other. Foundations (topic 'F') are the bridging booklets B1-B10. Every other skill is one booklet section, id 'booklet.section'. 'needs' lists direct prerequisites only. 'errors' are common mistakes from the IB subject reports (our own words). Generated by aa-sl/tools/make_skill_map.py.",
       'skills': skills}
(D / 'skill-map.json').write_text(json.dumps(out, indent=1, ensure_ascii=False) + '\n')
print(len(skills), 'skills')
