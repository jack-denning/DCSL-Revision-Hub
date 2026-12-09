"""Writes grade-boundaries.json and common-errors.json for the 0580 diagnostic and exam pages.
Thresholds are from the Cambridge grade threshold documents supplied (June 2025, November 2025, March 2026,
June 2026). Common errors are summarised in our own words from the Principal Examiner Reports for those
sessions (Papers 2 and 4 only). Run: python3 0580/diagnostic/make_refdata.py"""
import json
import pathlib

HERE = pathlib.Path(__file__).parent
G = ['A', 'B', 'C', 'D', 'E']
GO = ['A*', 'A', 'B', 'C', 'D', 'E']
raw = {
    # session: {variant: (P2 A..E, P4 A..E, overall A*..E)}
    'June 2025': {'1': ([64, 51, 38, 32, 26], [67, 55, 43, 36, 29], [156, 131, 106, 81, 68, 55]),
                  '2': ([76, 59, 43, 34, 26], [76, 60, 43, 34, 25], [176, 152, 119, 86, 68, 51]),
                  '3': ([78, 63, 49, 37, 26], [79, 64, 48, 37, 26], [178, 157, 127, 97, 74, 52])},
    'November 2025': {'1': ([74, 59, 43, 34, 25], [70, 55, 41, 32, 23], [172, 144, 114, 84, 66, 48]),
                      '2': ([69, 55, 41, 33, 25], [71, 56, 41, 33, 25], [169, 140, 111, 82, 66, 50]),
                      '3': ([77, 60, 44, 34, 25], [78, 62, 46, 37, 27], [177, 155, 122, 90, 71, 52])},
    'March 2026': {'2': ([68, 53, 38, 30, 23], [69, 53, 38, 31, 24], [168, 137, 106, 76, 61, 47])},
    'June 2026': {'1': ([64, 52, 40, 32, 24], [74, 62, 50, 41, 32], [162, 138, 114, 90, 73, 56]),
                  '2': ([75, 58, 41, 32, 23], [79, 62, 46, 36, 26], [177, 154, 120, 87, 68, 49]),
                  '3': ([79, 63, 47, 35, 24], [75, 61, 47, 36, 25], [177, 154, 124, 94, 71, 49])},
}
sessions = {}
for s, vs in raw.items():
    for v, (p2, p4, ov) in vs.items():
        sessions[f'{s} variant {v}'] = {'P2': dict(zip(G, p2)), 'P4': dict(zip(G, p4)), 'overall': dict(zip(GO, ov))}


def med(xs):
    xs = sorted(xs)
    n = len(xs)
    return xs[n // 2] if n % 2 else round((xs[n // 2 - 1] + xs[n // 2]) / 2)


median = {'P2': {g: med([x['P2'][g] for x in sessions.values()]) for g in G},
          'P4': {g: med([x['P4'][g] for x in sessions.values()]) for g in G},
          'overall': {g: med([x['overall'][g] for x in sessions.values()]) for g in GO}}
(HERE / 'grade-boundaries.json').write_text(json.dumps({
    'about': 'Lowest mark for each grade on 0580 Extended Paper 2 and Paper 4 (each out of 100) and overall (Paper 2 + Paper 4, out of 200), from the Cambridge grade threshold documents for the sessions supplied. A* exists only overall. Use the median for an approximate grade; boundaries vary a lot between variants.',
    'grades': GO, 'sessions': sessions, 'median': median}, indent=1) + '\n')

general = [
    'Keep full calculator values through a calculation and round only at the end; give answers to 3 s.f. (angles to 1 d.p.) unless told otherwise.',
    'Show working on the non-calculator paper: most marks lost were arithmetic slips in long calculations, so choose an efficient method.',
    'Answer the question asked: a probability, not a frequency; the value of n, not an expression with π in it; the 10th term, not the next term.',
    'Use the result of an earlier part when the question builds on it, rather than starting again.',
    "Don't assume what isn't given: a triangle isn't right-angled or isosceles, and lines aren't parallel, unless the question says so.",
    'Write letters and symbols clearly, and use correct vocabulary (translation, rotation, circumference).',
]
E = {
    '1.types': ['Giving the HCF when the LCM was asked for (or the reverse)', 'Listing prime factors instead of writing them as a product of powers'],
    '1.sets': ['Shading the region outside all the circles as well as the wanted region', 'Giving n(A) (a count) when P(A) (a probability) was asked for'],
    '2.rules': ['Changing a negative power to a positive one without taking the reciprocal', 'Multiplying the base by the power, e.g. 27^(2/3) as 18'],
    '2.algebra': ['Applying a power to only part of a bracket, e.g. (27x⁹)^(1/3) as 27x³', 'Equating powers before writing both sides with the same base (27 = 3³, not 9k)'],
    '2.standard': ['Writing 66 × 10³, which is not standard form', 'Getting the power of 10 wrong when dividing or taking roots'],
    '3.fractions': ['Subtracting fractions by subtracting numerators and denominators', 'Leaving an improper fraction when a mixed number was asked for'],
    '3.recurring': ['Subtracting multiples where the recurring digits do not line up', 'Treating a recurring decimal as if it stops (0.314 instead of 0.31̇4̇)'],
    '3.ordering': ['Working left to right and ignoring the order of operations', 'Dividing by a decimal by mistake in place value'],
    '4.bounds': ['Using ±0.5 when the measurement is to 1 d.p. (so ±0.05)', 'Dividing lower bound by lower bound for a minimum quotient'],
    '4.calculator': ['Typing a fraction without brackets round the numerator or denominator', 'Rounding before the final step'],
    '5.ratio': ['Dividing by the wrong total when sharing in a ratio', 'Writing ratios in the wrong order'],
    '5.rates': ['Converting km/h to m/s the wrong way round (× 3600 ÷ 1000 reversed)', 'Converting through the wrong currency or unit (gallons vs litres)'],
    '5.time': ['Adding a time difference when it should be subtracted', 'Writing times like 17 38 pm'],
    '6.change': ['Using the new value as the denominator for a percentage change', 'Finding the percentage of the amount instead of the percentage increase'],
    '6.reverse': ['Multiplying by 1.2 instead of dividing to undo a 20% increase', 'Taking a percentage of the sale price instead of the original'],
    '6.interest': ['Using compound interest when simple interest was asked for (or the reverse)', 'Rounding the multiplier before taking a root to find a rate'],
    '6.growth': ['Treating exponential decay as a fixed amount lost each day', 'Not setting up a multiplier equation such as 1250 × r⁶ = 1484'],
    '7.simplify': ['Adding surds directly: √40 + √160 ≠ √200', 'Not taking out the largest square factor'],
    '7.expand': ['Squaring only the surd part of 4√10', 'Errors multiplying an integer by a surd'],
    '7.rationalise': ['Multiplying by 3 − √5 instead of the conjugate 3 + √5', 'Simplifying the denominator wrongly (9 + 5 instead of 9 − 5)'],
    '8.substitution': ['Squaring after multiplying: 4 × 5² is not 20²', 'Sign errors when substituting negative numbers'],
    '8.expanding': ['(x + 4)² written as x² + 16', 'Losing terms or signs when expanding three brackets'],
    '8.factorising': ['Not taking out the highest common factor', 'Sign errors in factorising by grouping, e.g. 2x(5a + 3b) − 5(5a − 3b)'],
    '8.fractions': ['Cancelling terms rather than factors', 'Factorising a difference of two squares wrongly, e.g. (x − 5)(x − 5)'],
    '9.linear': ['Moving a term across without changing its sign', 'Not multiplying every term when clearing a bracket'],
    '9.fractional': ['Forgetting to multiply the whole-number term by the denominator', 'Errors with two-tiered fractions'],
    '9.simultaneous': ['Not multiplying every term before eliminating', 'Sign errors when subtracting equations'],
    '9.subject': ['Leaving the new subject on both sides', 'Square-rooting term by term: √(w² + 5x) ≠ w + √(5x)'],
    '10.factorising': ['Sign errors in the brackets, then the wrong roots', 'Giving the brackets as the answer instead of the values of x'],
    '10.square': ['Errors with the constant when completing the square', 'Losing the ± when square-rooting'],
    '10.formula': ['Errors in b² − 4ac with negative numbers (144 − 192 for 144 + 192)', 'Dividing only part of the numerator by 2a'],
    '10.forming': ['Not forming an equation from the words or diagram', 'Solving in a part that only asks to show the equation'],
    '10.nonlinear': ['Errors substituting a linear equation into a quadratic', 'Pairing x and y values wrongly at the end'],
    '11.numberline': ['Drawing the two parts of a double inequality separately', 'Using the wrong type of circle at an end point'],
    '11.solving': ['Not reversing the sign when dividing by a negative', 'Writing a single value instead of an inequality'],
    '11.regions': ['Swapping x and y in the inequalities', 'Using solid and dashed lines the wrong way round'],
    '12.continuing': ['Continuing differences when the sequence is geometric', 'Giving the next term instead of the term asked for'],
    '12.linear': ['Writing n + 6 instead of 6n + c', 'Substituting n = 0 instead of n = 1'],
    '12.nonlinear': ['Writing 2n for a sequence that doubles', 'Not spotting a cubic from a constant third difference'],
    '13.direct': ['Leaving out the constant k', 'Using y = kx when the question is about a square or root'],
    '13.inverse': ['Using direct proportion when inverse was asked for', 'Not finding k before the second part'],
    '14.distance': ['Reading the scale wrongly', 'Confusing speed with distance'],
    '14.speed': ['Using distance = speed × time while the speed is changing: use the area under the graph', 'Mixing units of time'],
    '14.gradient': ['Drawing a line that is not a tangent', 'Using change in x over change in y'],
    '15.tables': ['Squaring −1 as −1', 'Not drawing the right straight line to solve an equation from a graph'],
    '15.sketching': ['Missing intercepts or the shape near a repeated root', 'Wrong end behaviour of a cubic'],
    '15.exponential': ['Plotting negative values as positive', 'Misreading the axis scale'],
    '16.differentiating': ['Not differentiating the constant to 0', 'Differentiating dy/dx instead of y'],
    '16.tangents': ['Giving the y value at a point instead of the gradient', 'Not using dy/dx to find the gradient'],
    '16.turning': ['Not setting dy/dx = 0', 'Arithmetic errors finding the y-coordinate'],
    '17.notation': ['Treating the range of a function as a statistical range', 'Using g(x) = 8 when g(8) was asked for'],
    '17.inverse': ['Answer left in terms of y', 'Giving the reciprocal 1/f(x) instead of the inverse'],
    '17.composite': ['Doing the functions in the wrong order', 'Errors expanding after substituting'],
    '18.gradient': ['Inverting the gradient (change in x over change in y)', 'Subtracting coordinates in different orders'],
    '18.equations': ['Confusing vertical and horizontal lines (x = 2 vs y = 2)', 'Substituting a point not on the line'],
    '18.perpendicular': ['Taking the negative but not the reciprocal (or the reverse)', 'Using an end point instead of the midpoint for a bisector'],
    '19.vocabulary': ['Using words like edge or side for circumference', 'Naming the wrong polygon'],
    '19.symmetry': ['Counting lines of symmetry for a parallelogram', 'Confusing order of rotational symmetry with lines'],
    '19.constructions': ['Not using a ruler and compasses', 'Leaving out construction arcs'],
    '19.bearings': ['Not measuring clockwise from north', 'Giving 360 − θ instead of θ + 180 for a back bearing'],
    '20.similar': ['Assuming triangles are congruent when they are similar', 'Matching the wrong sides'],
    '20.areavolume': ['Using the length scale factor for area or volume', 'Using the volume scale factor for a height'],
    '21.facts': ['Assuming two angles are equal without a reason', 'Arithmetic slips in 180 − a − b'],
    '21.parallel': ['Assuming lines are parallel', 'Mixing up alternate and corresponding angles'],
    '21.polygons': ['Wrong formula for the interior angle sum', 'Treating a given angle as an exterior angle when it is not'],
    '22.angles': ['Assuming an angle is at the centre', 'Halving or doubling the wrong angle'],
    '22.chords': ['Forgetting the tangent–radius right angle', 'Not using the alternate segment theorem'],
    '23.units': ['Dividing by 100 instead of 10 000 for cm² to m²', 'Mixing units within a calculation'],
    '23.area': ['Leaving out ½ in the triangle or trapezium formula', 'Using a sloping side as the height'],
    '23.circles': ['Finding the minor sector when the major was asked for', 'Not adding the radii (or diameter) for a perimeter'],
    '23.compound': ['Rounding parts too early', 'Splitting a shape in a long way and losing accuracy'],
    '24.prisms': ['Finding surface area when volume was asked for', 'Including faces that are joined'],
    '24.cones': ['Using the vertical height instead of the slant height for the curved surface', 'Missing brackets: π(2R)² not π2R²'],
    '24.compound': ['Counting a face that is joined to another part', 'Using the wrong radius for one part'],
    '25.pythagoras': ['Adding instead of subtracting to find a shorter side', 'Using two sides that are not in the same right-angled triangle'],
    '25.sohcahtoa': ['Choosing the wrong ratio', 'Using right-angle trigonometry in a triangle that has no right angle'],
    '25.exact': ['Not knowing sin, cos and tan of 30°, 45° and 60° without a calculator', 'Listing a table of values but not choosing one'],
    '25.problems': ['Misreading angles of elevation and depression', 'Rounding an intermediate angle (60.2°) before the next step'],
    '26.graphs': ['Using the wrong symmetry of sine (360 − θ instead of 180 − θ)', 'Giving only one solution'],
    '26.sine': ['Assuming a right angle', 'Rounding the first angle before using it again'],
    '26.cosine': ['Calculating (a² + b² − 2ab)cos C', 'Using ½ab sin C with the wrong angle'],
    '27.lengths': ['Using sides from two different triangles in one Pythagoras', 'Not finding the diagonal of the base first'],
    '27.angles': ['Choosing the wrong angle between a line and a plane', 'Premature rounding'],
    '28.describing': ['Using words such as move or turn instead of translation or rotation', 'Missing the centre, direction or angle'],
    '28.images': ['Swapping x and y in a translation vector', 'Using the wrong mirror line or centre'],
    '29.column': ['Swapping the components', 'Not understanding |v| as length'],
    '29.position': ['Subtracting vectors that should be added', 'Giving a vector when coordinates were asked for'],
    '29.geometry': ['Reversing a vector: RS = s − r, not r − s', 'Showing two routes give the same vector is not the same as showing points are collinear'],
    '30.single': ['Giving a frequency instead of a probability', 'Not using that probabilities add to 1'],
    '30.frequency': ['Dividing instead of multiplying for expected frequency', 'Using the wrong total'],
    '30.combined': ['Assuming replacement when there is none', 'Adding when you should multiply, or missing an outcome'],
    '30.conditional': ['Using the whole sample instead of the given group', 'Multiplying the answer by 2 when order does not matter'],
    '31.averages': ['Giving the mode or the group instead of the mean', 'Using class widths instead of midpoints'],
    '31.charts': ['Misreading the scale', 'Using the wrong total for angles in a pie chart'],
    '31.scatter': ['Line of best fit not through the middle of the data', 'Describing correlation without the context'],
    '32.cumulative': ['Reading at 70 instead of 70% of the total', 'Misreading the scale'],
    '32.histograms': ['Dividing the class width by the frequency (or using frequency as height)', 'Assuming all classes are the same width'],
}
(HERE / 'common-errors.json').write_text(json.dumps({
    'about': 'Common student errors noted in the Cambridge 0580 Principal Examiner Reports (June 2025, November 2025, March 2026, June 2026; Papers 2 and 4), summarised in our own words and filed by booklet section.',
    'general': general, 'sections': E}, indent=1, ensure_ascii=False) + '\n')
print(len(sessions), 'sessions;', len(E), 'sections with errors; median', median)
