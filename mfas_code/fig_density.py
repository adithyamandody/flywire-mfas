"""Draw four connectomes' real/null ratio against density, swept by threshold.

usage: python3 -I fig_density.py density.tsv out.svg

TSV columns: series, label, thr, dens, real, null_mean, proved

  series   white | cookherm | cookmale | larva
  thr      synapse threshold the graph was cut at
  dens     connections per cell at that threshold
  real     real ceiling, per cent
  null_mean  mean null ceiling over that graph's five rebuilt nulls
  proved   above | below | no -- whether certificates settle the direction

Ratios are computed here from `real` and `null_mean`, so the figure cannot
disagree with its own inputs.

The figure makes one comparison. Each connectome is a line, and every line
**rises to the left**: thinning a graph raises its ratio against chance,
because a thinned random graph runs out of cycles faster than a thinned real
one runs out of reciprocated pairs. But the lines do not lie on top of one
another. In the shaded band -- 2.3 to 3.1 connections per cell -- five graphs
from two phyla sit at the same density with ratios from 0.712 to 2.159. So
density orders this quantity *within* a connectome and not *between*
connectomes, and the cross-system ordering is not a density artefact.

Pure stdlib, no plotting library.
"""
import csv, math, sys

src, out = sys.argv[1], sys.argv[2]

INK = "#1b1b1b"; GREY = "#8a8a8a"; LIGHT = "#dcdcdc"; BAND = "#f0ece4"
COL = {"white": "#8a8a8a", "cookherm": "#2d6a9f",
       "cookmale": "#b5562c", "larva": "#3f8f6b"}
ORDER = ["cookmale", "cookherm", "larva", "white"]
# series -> (threshold to anchor the label on, dx, dy, text-anchor)
LABEL = {"cookmale": (5, 11, -10, "start"),
         "cookherm": (5, 10, -10, "start"),
         "larva": (5, 0, -14, "middle"),
         "white": (5, 10, -11, "start")}
F = 'font-family="Helvetica,Arial,sans-serif"'

rows = {}
labels = {}
with open(src, newline="", encoding="utf-8") as f:
    r = csv.reader(f, delimiter="\t"); next(r)
    for series, label, thr, dens, real, nm, proved in r:
        rows.setdefault(series, []).append(
            dict(thr=int(thr), dens=float(dens), real=float(real),
                 nm=float(nm), ratio=float(real) / float(nm),
                 proved=proved.strip()))
        labels[series] = label
for v in rows.values():
    v.sort(key=lambda d: d["dens"])

W, H = 780, 470
L, R, T, B = 74, 178, 64, 62
XMIN, XMAX = 1.72, 22.5
YMIN, YMAX = 0.52, 2.30
BAND_LO, BAND_HI = 2.3, 3.1


def X(d):
    return L + (math.log10(d) - math.log10(XMIN)) / \
        (math.log10(XMAX) - math.log10(XMIN)) * (W - L - R)


def Y(r):
    return H - B - (r - YMIN) / (YMAX - YMIN) * (H - T - B)


p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
     f'viewBox="0 0 {W} {H}">',
     f'<rect width="{W}" height="{H}" fill="#ffffff"/>']

# the matched-density band
p.append(f'<rect x="{X(BAND_LO):.1f}" y="{T}" width="{X(BAND_HI)-X(BAND_LO):.1f}" '
         f'height="{H-T-B}" fill="{BAND}"/>')
p.append(f'<text x="{(X(BAND_LO)+X(BAND_HI))/2:.1f}" y="{T-8}" {F} font-size="10.5" '
         f'fill="{GREY}" text-anchor="middle">five graphs, one density</text>')

# axes
p.append(f'<line x1="{L}" y1="{H-B}" x2="{W-R}" y2="{H-B}" stroke="{INK}" stroke-width="1"/>')
p.append(f'<line x1="{L}" y1="{T}" x2="{L}" y2="{H-B}" stroke="{INK}" stroke-width="1"/>')

for g in (0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.2):
    y = Y(g)
    if abs(g - 1.0) < 1e-9:
        p.append(f'<line x1="{L}" y1="{y:.1f}" x2="{W-R}" y2="{y:.1f}" '
                 f'stroke="{INK}" stroke-width="1" stroke-dasharray="5,4"/>')
        p.append(f'<text x="{W-R+6}" y="{y+3.5:.1f}" {F} font-size="10.5" fill="{INK}">'
                 f'as recurrent as chance</text>')
    else:
        p.append(f'<line x1="{L}" y1="{y:.1f}" x2="{W-R}" y2="{y:.1f}" '
                 f'stroke="{LIGHT}" stroke-width="0.8"/>')
    p.append(f'<text x="{L-9}" y="{y+3.5:.1f}" {F} font-size="11" fill="{INK}" '
             f'text-anchor="end">{g:.1f}</text>')

for d in (2, 3, 5, 10, 20):
    x = X(d)
    p.append(f'<line x1="{x:.1f}" y1="{H-B}" x2="{x:.1f}" y2="{H-B+5}" '
             f'stroke="{INK}" stroke-width="1"/>')
    p.append(f'<text x="{x:.1f}" y="{H-B+19}" {F} font-size="11" fill="{INK}" '
             f'text-anchor="middle">{d}</text>')

# series
for s in ORDER:
    v = rows[s]
    c = COL[s]
    pts = " ".join(f"{X(d['dens']):.1f},{Y(d['ratio']):.1f}" for d in v)
    p.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2"/>')
    for d in v:
        x, y = X(d["dens"]), Y(d["ratio"])
        if d["proved"] == "above":
            p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{c}"/>')
        elif d["proved"] == "below":
            p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="#ffffff" '
                     f'stroke="{c}" stroke-width="2.4"/>')
        else:
            p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="{c}" '
                     f'opacity="0.55"/>')
    # labels are hand-placed: four series on one panel, and the automatic
    # "left end, above" rule runs the White label off the canvas.
    anchor_at, dx, dy, align = LABEL[s]
    d0 = [d for d in v if d["thr"] == anchor_at][0]
    p.append(f'<text x="{X(d0["dens"])+dx:.1f}" y="{Y(d0["ratio"])+dy:.1f}" {F} '
             f'font-size="11.5" fill="{c}" text-anchor="{align}" font-weight="bold">'
             f'{labels[s]}</text>')

# threshold annotations on the two ends of the larva, which is the long sweep
lv = rows["larva"]
for d, dy, anchor in ((lv[0], 16, "middle"), (lv[-1], -11, "end")):
    p.append(f'<text x="{X(d["dens"]):.1f}" y="{Y(d["ratio"])+dy:.1f}" {F} '
             f'font-size="10" fill="{COL["larva"]}" text-anchor="{anchor}">'
             f'&#8805;{d["thr"]}</text>')

# arrow: thinning moves a graph to the left
ax1, ax2, ay = X(13.0), X(7.2), T + 26
p.append(f'<line x1="{ax1:.1f}" y1="{ay}" x2="{ax2:.1f}" y2="{ay}" stroke="{GREY}" '
         f'stroke-width="1.3"/>')
p.append(f'<polygon points="{ax2:.1f},{ay} {ax2+8:.1f},{ay-3.5} {ax2+8:.1f},{ay+3.5}" '
         f'fill="{GREY}"/>')
p.append(f'<text x="{(ax1+ax2)/2:.1f}" y="{ay-7}" {F} font-size="10.5" fill="{GREY}" '
         f'text-anchor="middle">raising the synapse threshold</text>')

# titles
p.append(f'<text x="{L-56}" y="26" {F} font-size="13.5" fill="{INK}" '
         f'font-weight="bold">Thinning any connectome raises its ratio against chance '
         f'&#8212; but at one density</text>')
p.append(f'<text x="{L-56}" y="43" {F} font-size="13.5" fill="{INK}" '
         f'font-weight="bold">four connectomes still disagree threefold</text>')
p.append(f'<text x="{(L+W-R)/2:.1f}" y="{H-14}" {F} font-size="11.5" fill="{INK}" '
         f'text-anchor="middle">connections per cell (log scale)</text>')
p.append(f'<text x="18" y="{(T+H-B)/2:.1f}" {F} font-size="11.5" fill="{INK}" '
         f'text-anchor="middle" transform="rotate(-90 18 {(T+H-B)/2:.1f})">'
         f'irreducible recurrence, real / null</text>')

# key
ky = H - 30
p.append(f'<circle cx="{W-R+14}" cy="{ky-26}" r="5" fill="{GREY}"/>')
p.append(f'<text x="{W-R+24}" y="{ky-22.5}" {F} font-size="10" fill="{INK}">proved above</text>')
p.append(f'<circle cx="{W-R+14}" cy="{ky-10}" r="5" fill="#ffffff" stroke="{GREY}" stroke-width="2.4"/>')
p.append(f'<text x="{W-R+24}" y="{ky-6.5}" {F} font-size="10" fill="{INK}">proved below</text>')
p.append(f'<circle cx="{W-R+14}" cy="{ky+6}" r="3.4" fill="{GREY}" opacity="0.55"/>')
p.append(f'<text x="{W-R+24}" y="{ky+9.5}" {F} font-size="10" fill="{INK}">not proved</text>')

p.append('</svg>')
open(out, "w", encoding="utf-8").write("\n".join(p))
print(f"wrote {out}: {sum(len(v) for v in rows.values())} graphs, "
      f"{len(rows)} connectomes")
