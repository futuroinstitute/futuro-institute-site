import random
def ridge(seed, base, amp, peaks, rough=0.45, n=7, x0=-5, x1=215):
    rnd = random.Random(seed)
    pts = [(x0, base), (x1, base)]
    # seed key peaks
    keys = [(x0, base + rnd.uniform(-amp*.2, amp*.2))]
    for px, ph in peaks:
        keys.append((px, base - ph))
    keys.append((x1, base + rnd.uniform(-amp*.2, amp*.2)))
    keys.sort()
    pts = keys
    for it in range(n):
        new = []
        d = amp * (rough ** (it + 1))
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            new.append((ax, ay))
            new.append(((ax+bx)/2, (ay+by)/2 + rnd.uniform(-d, d)))
        new.append(pts[-1])
        pts = new
    return pts

def fillpath(pts, bottom=300):
    s = f"M{pts[0][0]:.2f},{bottom} " + " ".join(f"L{x:.2f},{y:.2f}" for x, y in pts) + f" L{pts[-1][0]:.2f},{bottom} Z"
    return s

def linepath(pts):
    return "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in pts)

# five ridges, back to front: (seed, base y, amp, peaks)
R5 = [
 (11, 214, 18, [(150, 46), (60, 22)]),
 (23, 230, 16, [(40, 30), (120, 20), (185, 26)]),
 (37, 246, 14, [(95, 26), (170, 16)]),
 (41, 262, 12, [(20, 20), (140, 18)]),
 (53, 278, 10, [(75, 14), (190, 12)]),
]
TONES = ["#24443a", "#1f3c31", "#1a3329", "#142a21", "#0e1d16"]

def svg_layered(sun=True, goldline=True):
    out = ['<svg class="bg" viewBox="0 0 210 297" preserveAspectRatio="xMidYMid slice" width="100%" height="100%">']
    ridges = [ridge(*r) for r in R5]
    if sun:
        px, py = 150, 214 - 46  # tallest peak of back ridge
        out.append(f'<circle cx="{px-1}" cy="{py+6}" r="15" fill="#cdb27f" opacity="0.95"/>')
    for pts, c in zip(ridges, TONES):
        out.append(f'<path d="{fillpath(pts)}" fill="{c}"/>')
    if goldline:
        out.append(f'<path d="{linepath(ridges[0])}" fill="none" stroke="#b08d4f" stroke-width="0.45"/>')
    out.append('</svg>')
    return "".join(out)

