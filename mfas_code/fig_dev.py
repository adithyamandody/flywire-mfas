"""Draw the *C. elegans* developmental series against its degree-matched nulls.

usage: python3 -I fig_dev.py development.tsv out.svg

TSV columns: series, label, age, dens, real, null_mean, proved

  series   witvliet | white | thin7 | thin8
  age      hours after birth (used only by the left panel)
  dens     connections per cell
  real     real ceiling, per cent
  null_mean  mean null ceiling over that graph's nulls, per cent
  proved   yes/no -- real FLOOR above every null's exhibited ceiling

Ratios are computed here from `real` and `null_mean`, so the figure cannot
disagree with its own inputs.

Two panels, because the whole point is that they disagree about what the
left one means. **Left**: ratio against age, which is the developmental
reading. **Right**: ratio against connections per cell, with the two adults
re-measured at raised synapse thresholds (`thin7`, `thin8`) so each sits at
the density of a younger brain. If thinning an adult walks it up the young
brains' curve, density explains the left panel and development does not.

Pure stdlib, no plotting library.
"""
import csv, sys

src, out = sys.argv[1], sys.argv[2]

INK = "#1b1b1b"; GREY = "#8a8a8a"; LIGHT = "#dcdcdc"
WV = "#2d6a9f"; WH = "#8a8a8a"; TH7 = "#b5562c"; TH8 = "#d9922f"
F = 'font-family="Helvetica,Arial,sans-serif"'

rows = []
with open(src, newline="", encoding="utf-8") as f:
    r = csv.reader(f, delimiter="\t"); next(r)
    for series, label, age, dens, real, nm, proved in r:
        rows.append(dict(series=series, label=label, age=float(age),
                         dens=float(dens), real=float(real), nm=float(nm),
                         ratio=float(real) / float(nm),
                         proved=proved.strip() == "yes"))

def pick(s):
    return [d for d in rows if d["series"] == s]

W, H = 980, 470
PT, PB = 96, 86
PH = H - PT - PB                      # plot height, shared by both panels
AL, AR = 70, 455                      # left panel x-range
BL, BR = 585, 955                     # right panel x-range

RMIN, RMAX = 0.70, 2.20               # ratio axis, shared

def y(r):
    return PT + PH * (RMAX - r) / (RMAX - RMIN)

s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
     f'<rect width="{W}" height="{H}" fill="white"/>']

s.append(f'<text x="24" y="30" {F} font-size="15" font-weight="bold" fill="{INK}">'
         'The ratio against chance falls as the worm matures &#8212; but thinning an adult brain raises it just as far</text>')
s.append(f'<text x="24" y="50" {F} font-size="11.5" fill="{GREY}">'
         'Real connectome divided by degree-matched nulls at equal solver effort. '
         'Filled markers are proved: the real floor exceeds every null&#8217;s exhibited ceiling.</text>')
s.append(f'<text x="24" y="68" {F} font-size="11.5" fill="{GREY}">'
         'Age and density rise together here (Spearman +0.99). Thinned to a newborn&#8217;s density, an adult sits FURTHER above its null than the newborn does.</text>')

# ---- shared ratio axis, drawn once per panel -------------------------------
for xl, xr in ((AL, AR), (BL, BR)):
    for g in (0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0):
        yy = y(g)
        wgt = "2" if g == 1.0 else "1"
        col = GREY if g == 1.0 else LIGHT
        s.append(f'<line x1="{xl}" y1="{yy:.1f}" x2="{xr}" y2="{yy:.1f}" '
                 f'stroke="{col}" stroke-width="{wgt}"/>')
        if xl == AL:
            s.append(f'<text x="{xl-9}" y="{yy+4:.1f}" {F} font-size="11" fill="{GREY}" '
                     f'text-anchor="end">{g:.1f}</text>')
s.append(f'<text x="20" y="{PT+PH/2:.0f}" {F} font-size="12" fill="{INK}" '
         f'text-anchor="middle" transform="rotate(-90 20 {PT+PH/2:.0f})">real / null</text>')
s.append(f'<text x="{AL-9}" y="{y(1.0)-9:.1f}" {F} font-size="9.5" fill="{GREY}" '
         f'text-anchor="end">chance</text>')

def marker(d, cx, col):
    o = []
    if d["proved"]:
        o.append(f'<circle cx="{cx:.1f}" cy="{y(d["ratio"]):.1f}" r="5.5" fill="{col}"/>')
    else:
        o.append(f'<circle cx="{cx:.1f}" cy="{y(d["ratio"]):.1f}" r="5.5" fill="white" '
                 f'stroke="{col}" stroke-width="2"/>')
    return o

# ---- LEFT: ratio against age ----------------------------------------------
wv = sorted(pick("witvliet"), key=lambda d: d["age"])
AMAX = 55.0
ax = lambda a: AL + (AR - AL) * a / AMAX
for a in (0, 10, 20, 30, 40, 50):
    s.append(f'<text x="{ax(a):.1f}" y="{PT+PH+20:.0f}" {F} font-size="11" fill="{GREY}" '
             f'text-anchor="middle">{a}</text>')
s.append(f'<text x="{(AL+AR)/2:.0f}" y="{PT+PH+42:.0f}" {F} font-size="12" fill="{INK}" '
         f'text-anchor="middle">hours after birth</text>')
s.append('<polyline points="' +
         " ".join(f'{ax(d["age"]):.1f},{y(d["ratio"]):.1f}' for d in wv) +
         f'" fill="none" stroke="{WV}" stroke-width="1.6" opacity="0.55"/>')
for d in wv:
    s += marker(d, ax(d["age"]), WV)
for d in pick("white"):
    cx = ax(50)
    s.append(f'<path d="M{cx-6:.1f},{y(d["ratio"]):.1f} L{cx:.1f},{y(d["ratio"])-6:.1f} '
             f'L{cx+6:.1f},{y(d["ratio"]):.1f} L{cx:.1f},{y(d["ratio"])+6:.1f} Z" fill="{WH}"/>')
    s.append(f'<text x="{cx-11:.1f}" y="{y(d["ratio"])+4:.1f}" {F} font-size="10.5" '
             f'fill="{WH}" text-anchor="end">White 1986, same volume</text>')
nb = wv[0]
s.append(f'<text x="{ax(nb["age"])+10:.1f}" y="{y(nb["ratio"])+4:.1f}" {F} font-size="11" '
         f'fill="{WV}">newborn, {nb["ratio"]:.2f}&#215;</text>')
tw = [d for d in wv if d["age"] == 50]
if len(tw) == 2:
    lo, hi = sorted(d["ratio"] for d in tw)
    s.append(f'<line x1="{ax(50)+13:.1f}" y1="{y(lo):.1f}" x2="{ax(50)+13:.1f}" '
             f'y2="{y(hi):.1f}" stroke="{INK}" stroke-width="1.4"/>')
    s.append(f'<text x="{ax(50)+18:.1f}" y="{(y(lo)+y(hi))/2+4:.1f}" {F} font-size="10.5" '
             f'fill="{INK}">two isogenic adults: {hi-lo:.3f}</text>')

# ---- RIGHT: ratio against density -----------------------------------------
DMAX = 6.2
bx = lambda v: BL + (BR - BL) * (v - 1.6) / (DMAX - 1.6)
for v in (2, 3, 4, 5, 6):
    s.append(f'<text x="{bx(v):.1f}" y="{PT+PH+20:.0f}" {F} font-size="11" fill="{GREY}" '
             f'text-anchor="middle">{v}</text>')
s.append(f'<text x="{(BL+BR)/2:.0f}" y="{PT+PH+42:.0f}" {F} font-size="12" fill="{INK}" '
         f'text-anchor="middle">connections per cell</text>')
for name, col in (("witvliet", WV), ("thin7", TH7), ("thin8", TH8)):
    g = sorted(pick(name), key=lambda d: d["dens"])
    if len(g) > 1:
        s.append('<polyline points="' +
                 " ".join(f'{bx(d["dens"]):.1f},{y(d["ratio"]):.1f}' for d in g) +
                 f'" fill="none" stroke="{col}" stroke-width="1.6" opacity="0.55"'
                 + ('' if name == "witvliet" else ' stroke-dasharray="4,3"') + '/>')
    for d in g:
        s += marker(d, bx(d["dens"]), col)
for d in pick("white"):
    cx = bx(d["dens"])
    s.append(f'<path d="M{cx-6:.1f},{y(d["ratio"]):.1f} L{cx:.1f},{y(d["ratio"])-6:.1f} '
             f'L{cx+6:.1f},{y(d["ratio"]):.1f} L{cx:.1f},{y(d["ratio"])+6:.1f} Z" fill="{WH}"/>')

LY = PT + PH + 62
for i, (col, txt, dash) in enumerate((
        (WV, "Witvliet 1&#8211;8, as published", False),
        (TH7, "adult 7, thinned", True),
        (TH8, "adult 8, thinned", True))):
    lx = BL - 310 + i * 190
    s.append(f'<line x1="{lx}" y1="{LY-4}" x2="{lx+22}" y2="{LY-4}" stroke="{col}" '
             f'stroke-width="2"' + (' stroke-dasharray="4,3"' if dash else '') + '/>')
    s.append(f'<circle cx="{lx+11}" cy="{LY-4}" r="4.5" fill="{col}"/>')
    s.append(f'<text x="{lx+29}" y="{LY}" {F} font-size="11" fill="{INK}">{txt}</text>')

s.append('</svg>')
open(out, "w", encoding="utf-8").write("\n".join(s))
print(f"wrote {out}")
for d in rows:
    print(f"  {d['series']:<9s} {d['label']:<22s} dens {d['dens']:5.2f}  "
          f"{d['real']:6.3f}% / {d['nm']:6.3f}%  ratio {d['ratio']:.3f}"
          + ("  proved above" if d["proved"] else ""))
