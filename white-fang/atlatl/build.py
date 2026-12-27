from pathlib import Path
from html import escape
import sys
root=Path(__file__).resolve().parent
rows=[l.split('|') for l in (root/'plates.txt').read_text().splitlines()]
assert len(rows)==12 and all(len(r)==12 for r in rows)
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'site'
out.mkdir(exist_ok=True,parents=True)
base=[('rag','2D RAG'),('beacons','Beacon geometry'),('bifocal','Bifocal vision'),('balance','Color &amp; contrast'),('oscillator','Learning oscillator'),('perspective','PiDog POV')]
def row(n):
    links=''.join('<a '+('aria-current="page" ' if i==n else '')+f'href="/atlatl/{i:02}.html"><b>{i:02}</b> {r[0]}</a>' for i,r in enumerate(rows,1))
    return '<div class="wf-atlas" role="navigation" aria-label="ATLATL posters"><strong>ATLATL</strong>'+links+'</div>'
navcss=""" .wf-atlas{display:flex;align-items:center;flex:1 0 100%;width:100%;min-width:0;box-sizing:border-box;gap:4px;border-top:1px solid #34494d;padding-top:8px;overflow-x:auto;scrollbar-width:thin;white-space:nowrap;font:13px system-ui;color:#b8c9c9;text-align:left;letter-spacing:normal;text-transform:none;pointer-events:auto}.wf-atlas strong{font:700 11px system-ui;letter-spacing:.16em;color:#87cbbd;margin-right:9px}.wf-atlas a{display:inline-block;flex:0 0 auto;color:#c3d1d0;padding:6px 8px;border-radius:4px;text-decoration:none;font:13px system-ui}.wf-atlas b{font:11px monospace;color:#81b9b1}.wf-atlas a:hover,.wf-atlas a:focus-visible,.wf-atlas a[aria-current]{background:#284143;color:#fff;box-shadow:inset 0 0 0 1px #67958f}"""
(out/'row.inc').write_text('<style>'+navcss+'</style>'+row(0))
links=''.join(f'<a href="/{p}">{t}</a>' for p,t in base)
css=(root/'style.css').read_text()+navcss
js=(root/'art.js').read_text()
for i,r in enumerate(rows,1):
    short,title,guest,repo,color,q,hero,caption,detail,why,ask,test=map(escape,r)
    companion,=[p for p in (root/'directives').glob(f'{i:02}-*/VITRA.md')]
    question,_,intent=companion.read_text().split('\n## ',1)[1].splitlines()[:3]
    assert question.endswith('?') and intent
    page=f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title} · White Fang</title>
<style>:root{{--accent:#{color}}}{css}</style>
<header class="wf-nav"><div class="brand">WHITE FANG <span>/ OPTICAL LABORATORY</span></div><nav>{links}</nav>{row(i)}</header>
<main><div class="kicker">ATLATL &nbsp; / &nbsp; {['Perception','Representation','Agency'][[1,1,2,2,2,1,0,1,1,0,0,1][i-1]]} &nbsp; + &nbsp; <a href="https://github.com/{repo}">{guest} ↗</a></div>
<h1>{title}</h1><p class="lead">{q}</p>
<section><article><div class="cap"><h2>{hero}</h2><small>PLATE {i:02} / 12</small></div>
<canvas id="hero" width="2000" height="1000" role="img" aria-label="{caption}">{caption}</canvas><p>{caption}</p></article>
<aside><article><div class="cap"><h2>{detail}</h2></div><canvas id="chart" width="800" height="430" role="img" aria-label="{why}">{why}</canvas><p>{why}</p></article>
<article class="trial"><small>PROPOSED EXPERIMENT</small><p>{test}</p></article></aside></section>
<div class="arc"><div><small>VITRA’S QUESTION &nbsp; / &nbsp; {i:02}</small><h2>{escape(question)}</h2></div><p>{escape(intent)}</p></div>
<footer><div><small>AN OPEN QUESTION &nbsp; / &nbsp; {guest}</small><h2>{ask}</h2></div><a href="/atlatl/{i%12+1:02}.html">Next · {rows[i%12][1]} →</a></footer>
<div class="note">Independent concept study &nbsp; · &nbsp; Illustrative data only &nbsp; · &nbsp; No live inputs or physical commands</div></main>
<script>const N={i},accent='#{color}';{js}</script></html>"""
    (out/f'{i:02}.html').write_text(page)
