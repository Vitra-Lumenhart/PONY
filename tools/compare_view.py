"""Draw a matched pair of chest projections using only the two packaged atlases."""
import csv
import gzip
import math
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[1]
VIEW = 806


def read(revision):
    path = ROOT / "optics" / revision / "optical_atlas.csv.gz"
    with gzip.open(path, "rt", newline="") as stream:
        rows = [r for r in csv.DictReader(stream)
                if int(r["view_id"]) == VIEW and r["led_id"].startswith("RGB chest")]
    assert len(rows) == 11 and all(r["visible"] == "1" for r in rows)
    return {r["led_id"]: (1920 * float(r["u_norm"]), 1080 * float(r["v_norm"]))
            for r in rows}


def draw():
    before, after = read("r001"), read("r002")
    assert before.keys() == after.keys()
    distance = median(math.dist(before[k], after[k]) for k in before)
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 332" width="1200" height="332" role="img">',
           '<title>Simulated chest emitter projections, camera sample 806</title>',
           '<desc>Matched camera view. Eleven circles mark the baseline and eleven crosses the revised board.</desc>',
           '<rect width="1200" height="332" rx="18" fill="#101f2b"/>',
           '<g font-family="DejaVu Sans, sans-serif" fill="#ecf5f6">',
           '<text x="50" y="53" font-size="29" font-weight="bold">Where does the camera see each LED?</text>',
           '<text x="1150" y="52" text-anchor="end" font-size="18" fill="#b6cbd3">SIMULATION  /  VIEW 806</text>']
    for x in range(60, 1141, 60):
        svg.append(f'<path d="M{x} 84v152" stroke="#223b4a"/>')
    for y in range(90, 236, 35):
        svg.append(f'<path d="M60 {y}h1080" stroke="#223b4a"/>')

    def project(pos):
        return 600 + (pos[0] - 750) * .96, 162 + (pos[1] - 780) * .96

    def marks(x, y, cross):
        if cross:
            return f'<path d="M{x-8:.2f} {y:.2f}h16m-8 -8v16" stroke="#75efcb" stroke-width="4" stroke-linecap="round"/>'
        return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="7.5" stroke="#ffb579" stroke-width="3.5" fill="#101f2b"/>'

    for key in sorted(before):
        x, y = project(before[key])
        u, v = project(after[key])
        svg.append(f'<path d="M{x:.2f} {y:.2f}L{u:.2f} {v:.2f}" stroke="#7d97a7" stroke-width="1.7" stroke-dasharray="4 3"/>')
        svg.extend([marks(x, y, False), marks(u, v, True)])
    svg.extend([marks(61, 283, False), marks(330, 283, True),
                '<text x="83" y="290" font-size="21">R001 · vertical</text>',
                '<text x="354" y="290" font-size="21">R002 · tilted 28°</text>',
                f'<text x="1150" y="290" font-size="21" text-anchor="end" fill="#c6dae2">Median shift in this crop: {distance:.1f} px</text>',
                '</g></svg>'])
    return "\n".join(svg) + "\n"


if __name__ == "__main__":
    (ROOT / "docs" / "chest-projection.svg").write_text(draw(), encoding="utf-8")
