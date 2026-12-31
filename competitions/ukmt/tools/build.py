"""Build the UKMT booklets (competitions/ukmt/booklets/*.js) and their diagrams from every specs_*.py here.

Run from the repository folder:  python3 competitions/ukmt/tools/build.py
Then check them:                  node competitions/ukmt/tools/test.js
Uses the 0580 booklet writer (0580/tools/build.py). Every 'chk' is compared with the answer before anything is written.
"""
import importlib
import importlib.util
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent
SITE = HERE.parent
ROOT = SITE.parents[1]
spec = importlib.util.spec_from_file_location('build0580', ROOT / '0580/tools/build.py')
B = importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)
B.COURSE = 'UKMT challenges'
del sys.modules['common']                      # 0580 has its own common.py
sys.path.insert(0, str(HERE))
import figs  # noqa: E402
MODS = [importlib.import_module(p.stem) for p in sorted(HERE.glob('specs_*.py'))]   # ids starting T are the toolkit

books = [(b, b['id'].startswith('T')) for m in MODS for b in m.BOOKLETS]
outs = {b['file']: B.web_booklet(b, f) for b, f in books}
missing = [b['id'] + ' ' + (q['stem'] or '')[:40] for b, _ in books for s in b['sections'] for q in s['qs'] for p in q['parts'] if 'chk' not in p]
if missing:
    sys.exit(f'no independent check: {missing}')
B.run_checks([b for b, _ in books])
print(figs.save_all(), 'diagrams')
topics = (SITE / 'topics.js').read_text()
for b, _ in books:
    src = outs[b['file']].replace('/* 0580 ', '/* UKMT ').replace('0580/tools/', 'competitions/ukmt/tools/')
    for name in re.findall(r'src=\\"figs/(\w+)\.svg', src):
        assert (SITE / f'figs/{name}.svg').exists(), name
    (SITE / b['file']).write_text(src)
    topics = re.sub(r"(\{ id: '" + b['id'] + r"',[^\n]*?file: )'[^']*'", lambda m: m.group(1) + repr(b['file']), topics)
    print('wrote', b['file'])
(SITE / 'topics.js').write_text(topics)
