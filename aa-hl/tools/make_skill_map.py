"""Writes aa-hl/diagnostic/skill-map.json: the AA HL skill map.

HL papers examine the whole SL course as well as the HL topics, so the map is the AA SL skill map
(aa-sl/diagnostic/skill-map.json: bridging foundations B1-B10 and the SL core sections) plus one skill per
HL booklet section (topic 'H1'..'H17', id 'H5.roots' etc., as in sections.json and paper-tags.json).
A few tiny HL sections share a skill (see MERGED), and proof sections are left out because proofs can't be
marked online. 'needs' = direct prerequisites, which may point into the SL skills.
Common errors for HL skills come from aa-hl/diagnostic/common-errors.json; SL skills keep theirs.
Run: python3 aa-hl/tools/make_skill_map.py
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
D = ROOT / 'aa-hl' / 'diagnostic'
SL = json.loads((ROOT / 'aa-sl' / 'diagnostic' / 'skill-map.json').read_text())['skills']
CE = json.loads((D / 'common-errors.json').read_text())['sections']

# HL sections folded into another skill (kept in step with MERGE in aa-hl/diagnostic/skills.py)
MERGED = {'H7.polynomial': 'H7.modulus', 'H13.principles': 'H13.limits', 'H15.yaxis': 'H15.yvolumes',
          'H17.limits': 'H17.standard'}

H = [
 # topic, id, name, covers, needs
 ('H1', 'H1.counting', 'Counting principles', 'Permutations and combinations; arrangements with restrictions; splitting into groups', ['B10']),
 ('H1', 'H1.binomial', 'Extended binomial theorem', '(1 + x)ⁿ for negative and fractional n, its validity, and approximations', ['3.terms', 'B2']),
 ('H1', 'H1.partial', 'Partial fractions', 'Splitting rational expressions with distinct linear factors in the denominator', ['B3', 'B5']),
 ('H2', 'H2.arithmetic', 'Complex arithmetic', 'Adding, multiplying and dividing a + bi; the conjugate and modulus', ['B3']),
 ('H2', 'H2.equations', 'Complex equations', 'Equating real and imaginary parts; complex roots of quadratics', ['H2.arithmetic', '6.equations']),
 ('H2', 'H2.argand', 'The Argand diagram', 'Plotting complex numbers; distances and simple loci', ['H2.arithmetic', 'B7']),
 ('H3', 'H3.polar', 'Polar and Euler form', 'Modulus and argument, r cis θ and re^{iθ}; converting forms; products and quotients', ['H2.argand', '10.unitcircle']),
 ('H3', 'H3.demoivre', "De Moivre's theorem", 'Powers and nth roots of complex numbers', ['H3.polar']),
 ('H3', 'H3.conjugate', 'Conjugate roots', 'Complex roots of real polynomials come in conjugate pairs; real quadratic factors', ['H2.equations', 'H5.factor']),
 ('H4', 'H4.systems', 'Systems of linear equations', 'Three equations in three unknowns: unique, no or infinitely many solutions', ['B5']),
 ('H5', 'H5.factor', 'Factor and remainder theorems', 'f(a) as the remainder; unknown coefficients; factorising cubics and quartics', ['B3', '6.equations']),
 ('H5', 'H5.roots', 'Sum and product of roots', 'Sum and product of the roots of a polynomial; equations with related roots', ['H5.factor']),
 ('H5', 'H5.graphs', 'Graphs of polynomials', 'Shapes of polynomial graphs, repeated roots and sketching', ['H5.factor', '5.features']),
 ('H6', 'H6.rational', 'Rational functions', 'Vertical, horizontal and oblique asymptotes; quadratic over linear', ['7.rational', 'H5.factor']),
 ('H6', 'H6.symmetry', 'Odd, even and self-inverse functions', 'f(−x) = f(x) or −f(x); self-inverse functions', ['4.inverse', '5.transformations']),
 ('H6', 'H6.transformations', 'Further graph transformations', 'Graphs of |f(x)|, f(|x|) and 1/f(x); combined transformations', ['5.transformations', '7.rational']),
 ('H7', 'H7.modulus', 'Inequalities and modulus', 'Polynomial and rational inequalities; modulus equations and inequalities', ['6.equations', 'H6.transformations']),
 ('H8', 'H8.reciprocal', 'Reciprocal and inverse trig', 'sec, cosec and cot; their Pythagorean identities; arcsin, arccos and arctan', ['10.identities', '4.inverse']),
 ('H8', 'H8.compound', 'Compound angle identities', 'sin, cos and tan of A ± B; exact values; proving identities', ['10.identities']),
 ('H9', 'H9.basics', 'Vector basics', 'Position vectors, magnitude, unit vectors, dividing a line segment', ['8.distance']),
 ('H9', 'H9.scalar', 'The scalar product', 'a · b, the angle between two vectors, perpendicular vectors', ['H9.basics', '9.cosine']),
 ('H10', 'H10.equations', 'Equations of a line', 'Vector, parametric and Cartesian equations of a line; motion with vectors', ['H9.basics']),
 ('H10', 'H10.relationships', 'Relationships between lines', 'Parallel, intersecting and skew lines; angles; shortest distance to a line', ['H10.equations', 'H9.scalar', 'B5']),
 ('H11', 'H11.vector', 'The vector product', 'a × b; areas of triangles and parallelograms; volumes', ['H9.scalar']),
 ('H11', 'H11.planes', 'Equations of planes', 'Vector and Cartesian equations of a plane; the normal vector', ['H11.vector', 'H10.equations']),
 ('H11', 'H11.intersections', 'Intersections and angles with planes', 'Line–plane and plane–plane intersections, angles and distances', ['H11.planes', 'H10.relationships']),
 ('H12', 'H12.bayes', "Bayes' theorem", 'Total probability and reversing a conditional probability', ['14.conditional']),
 ('H12', 'H12.discrete', 'Variance of discrete variables', 'Var(X), E(aX + b) and Var(aX + b)', ['15.drv']),
 ('H12', 'H12.continuous', 'Continuous random variables', 'Probability density functions: probabilities, mode, median, mean and variance', ['20.definite', 'H12.discrete']),
 ('H13', 'H13.limits', "Limits and l'Hôpital's rule", "First principles and continuity; limits at a point and at infinity; l'Hôpital's rule", ['18.chain']),
 ('H13', 'H13.implicit', 'Implicit differentiation', 'dy/dx for implicitly defined curves, including second derivatives', ['18.productquotient']),
 ('H13', 'H13.rates', 'Related rates', 'Rates of change linked by the chain rule; harder optimisation', ['18.chain', '19.optimisation']),
 ('H14', 'H14.standard', 'Further derivatives and integrals', 'tan, sec, cosec, cot, aˣ, logₐx and inverse trig: derivatives and matching integrals', ['18.chain', 'H8.reciprocal', '20.inspection']),
 ('H14', 'H14.partial', 'Integrating with partial fractions', 'Integrals of rational functions by splitting into partial fractions', ['H1.partial', '20.inspection']),
 ('H14', 'H14.substitution', 'Integration by substitution', 'Changing variable, including changing the limits', ['20.inspection', 'H14.standard']),
 ('H14', 'H14.parts', 'Integration by parts', 'Integration by parts, applied twice, and reduction formulae', ['20.definite', '18.productquotient']),
 ('H15', 'H15.xvolumes', 'Volumes about the x-axis', 'V = π∫y² dx', ['20.definite']),
 ('H15', 'H15.yvolumes', 'Areas and volumes with respect to y', 'Area between a curve and the y-axis; V = π∫x² dy', ['20.definite', 'B4']),
 ('H16', 'H16.euler', "Euler's method", 'Numerical solution of dy/dx = f(x, y) with a step h; over- and underestimates', ['17.tangents']),
 ('H16', 'H16.separable', 'Separating variables', 'Solving dy/dx = f(x)g(y) with an initial condition', ['20.inspection', '1.logs']),
 ('H16', 'H16.homogeneous', 'Homogeneous equations', 'The substitution y = vx', ['H16.separable', '18.productquotient']),
 ('H16', 'H16.integrating', 'Integrating factors', 'dy/dx + P(x)y = Q(x) with the integrating factor e^(∫P dx)', ['H16.separable', 'H14.standard']),
 ('H17', 'H17.finding', 'Finding Maclaurin series', 'Maclaurin series from repeated differentiation', ['18.chain', '18.second']),
 ('H17', 'H17.standard', 'Using Maclaurin series', 'Substituting into, multiplying and integrating standard series; approximations and limits', ['H17.finding', 'H1.binomial']),
]

skills = list(SL)
for t, i, n, c, nd in H:
    errs = list(CE.get(i, []))
    for m, into in MERGED.items():
        if into == i:
            errs += CE.get(m, [])
    skills.append({'id': i, 'topic': t, 'name': n, 'covers': c, 'needs': nd, 'errors': errs[:2]})
ids = {s['id'] for s in skills}
for s in skills:
    for n in s['needs']:
        assert n in ids, f"{s['id']} needs unknown skill {n}"
out = {'about': "How AA HL skills build on each other. The SL part is the AA SL skill map: foundations (topic 'F') are the bridging booklets B1-B10, and every SL core skill is one SL booklet section ('17.tangents'). HL skills (topic 'H1'-'H17') are one HL booklet section each ('H5.roots'); proofs are left out. 'needs' lists direct prerequisites only. 'errors' are common mistakes from the IB subject reports (our own words). Generated by aa-hl/tools/make_skill_map.py.",
       'skills': skills}
(D / 'skill-map.json').write_text(json.dumps(out, indent=1, ensure_ascii=False) + '\n')
print(len(skills), 'skills:', len(SL), 'from SL and', len(H), 'HL')
