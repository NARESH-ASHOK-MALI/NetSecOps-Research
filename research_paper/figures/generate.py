"""Write IEEE column-width vector figures from the locked summary."""
import csv
from pathlib import Path
here = Path(__file__).resolve().parent
with (here.parents[2] / 'research/results/conditions.csv').open() as f:
    rows = list(csv.DictReader(f))
for metric, axis, limit in [('width','Mean interval width (percentage points)',80), ('power','Promotion probability when better (percent)',20)]:
    ticks = range(0,limit+1,limit//4)
    out = [r'\begin{tikzpicture}[x=.046cm,y=.48cm,font=\scriptsize]']
    for j,(source,scenario,mark,color) in enumerate([('ULB','observed','square*','black'),('simulation','stationary','*','blue!65!black')]):
        vals = sorted((float(r['reserve'])*100,float(r[metric])*100) for r in rows if r['source']==source and r['scenario']==scenario and r['orientation']=='LR-RF' and r['method']=='directional' and float(r['capacity'])==.01)
        assert [x for x,y in vals]==[0,10,20,40]
        coords=' '.join(f'({x*3},{y/limit*4:.5f})' for x,y in vals)
        out.append(r'\draw['+color+(','+'dashed' if j else '')+r'] plot[mark='+mark+r',mark size=1.6pt] coordinates {'+coords+'};')
        out.append(r'\draw['+color+(','+'dashed' if j else '')+f'] ({j*68},5.15)--++(12,0) node[right,black] {{{source}}};')
    for x in [0,10,20,40]:
        out.append(r'\draw '+f'({x*3},0)--++(0,-.12) node[below] {{{x}}};')
    for t in ticks:
        out.append(r'\draw '+f'(0,{4*t/limit})--++(-1.4,0) node[left] {{{t}}};')
    out.extend([r'\draw (0,4.2)--(0,0)--(123,0);',r'\node at (60,-1.18) {Audit reserve (percent of review slots)};',r'\node[anchor=west] at (-8,4.55) {'+axis+r'};',r'\end{tikzpicture}'])
    (here/(metric+'.tex')).write_text('\n'.join(out)+'\n')
