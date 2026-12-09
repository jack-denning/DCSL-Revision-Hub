"""Copy the diagrams from the department's 0580 PDFs into 0580/figs/*.png (shown in questions with img()).

Run from the repository folder:  python3 0580/tools/make_figs.py   (needs PyMuPDF: pip install pymupdf)
Each entry: name -> (booklet number, page, [x0, y0, x1, y1] in PDF points).
"""
import pathlib
import fitz

SITE = pathlib.Path(__file__).resolve().parents[1]
FIGS = {
    '01-q9a': (1, 2, [156, 62, 250, 124]),
    '01-q9b': (1, 2, [279, 62, 373, 124]),
    '01-q9c': (1, 2, [401, 62, 495, 124]),
    '11-q1a': (11, 1, [104, 262, 262, 294]),
    '11-q1b': (11, 1, [300, 262, 458, 294]),
    '11-q5': (11, 1, [396, 611, 512, 718]),
    '11-q8': (11, 2, [394, 135, 512, 248]),
    '14-q1': (14, 1, [150, 267, 462, 412]),
    '14-q2': (14, 1, [330, 556, 526, 690]),
    '14-q4': (14, 2, [338, 108, 534, 254]),
    '15-q6': (15, 1, [200, 708, 452, 798]),
    '18-q5': (18, 1, [392, 540, 512, 650]),
    '20-q2': (20, 1, [392, 316, 522, 432]),
    '20-q3': (20, 1, [384, 443, 530, 551]),
    '21-q3': (21, 1, [360, 472, 520, 575]),
    '21-q7': (21, 2, [400, 205, 512, 305]),
    '20-q8': (20, 2, [398, 194, 516, 290]),
    '22-q1': (22, 1, [400, 266, 518, 360]),
    '22-q2': (22, 1, [395, 365, 525, 463]),
    '22-q3': (22, 1, [405, 473, 512, 571]),
    '22-q4': (22, 1, [405, 579, 515, 671]),
    '22-q5': (22, 1, [405, 679, 515, 781]),
    '22-q6': (22, 2, [398, 47, 525, 134]),
    '22-q7': (22, 2, [385, 236, 525, 339]),
    '22-q9': (22, 2, [398, 436, 525, 523]),
    '22-q10': (22, 2, [405, 544, 516, 648]),
    '23-q5': (23, 2, [372, 110, 532, 196]),
    '23-q9': (23, 2, [420, 405, 512, 512]),
}


def main():
    out = SITE / 'figs'
    out.mkdir(exist_ok=True)
    for name, (n, page, rect) in FIGS.items():
        pdf = next((SITE / 'pdfs').glob(f'0580-{n:02d}-*.pdf'))
        p = fitz.open(pdf)[page - 1]
        p.get_pixmap(matrix=fitz.Matrix(3, 3), clip=fitz.Rect(rect)).save(out / f'{name}.png')
    print(len(FIGS), 'diagrams written')


if __name__ == '__main__':
    main()
