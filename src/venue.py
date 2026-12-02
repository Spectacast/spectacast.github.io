"""The venue picture: one drawing of a hybrid congress, with every module where it works.

A small isometric scene (two halls, the control room, the doors, the people online) drawn as inline SVG.
Nothing in the drawing is text, so the same picture serves every language; the labels and the captions
are HTML laid over it by visuals.venue(). Parts carry classes v-s1 … v-s5: site.css lights the parts of
the current step (data-step on the figure, moved on by site.js) and shows everything when nothing moves.
"""

S = 20.0                 # one unit of the venue in drawing units
OX, OY = 340.0, 96.0     # where the venue's back corner sits in the drawing
W, H = 800, 500          # the drawing


def P(x, y, z=0.0):
    """A point of the venue on the drawing: x runs down to the right, y down to the left, z up."""
    return (OX + (x - y) * S, OY + (x + y) * S / 2 - z * S)


def pts(points):
    return ' '.join(f'{X:.1f},{Y:.1f}' for X, Y in points)


def poly(points, cls, extra=''):
    return f'<polygon class="{cls}" points="{pts(points)}"{extra}/>'


def line(points, cls, extra=''):
    return f'<polyline class="{cls}" points="{pts(points)}"{extra}/>'


def island(x0, y0, x1, y1, h, cls=''):
    """A room cut open: its floor and the two walls at the back."""
    floor = poly([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], 'v-floor')
    back = poly([P(x0, y0), P(x1, y0), P(x1, y0, h), P(x0, y0, h)], 'v-wall')
    side = poly([P(x0, y0), P(x0, y1), P(x0, y1, h), P(x0, y0, h)], 'v-wall v-side')
    edge = poly([P(x0, y1), P(x1, y1), P(x1, y1, -0.35), P(x0, y1, -0.35)], 'v-edge')
    edge2 = poly([P(x1, y0), P(x1, y1), P(x1, y1, -0.35), P(x1, y0, -0.35)], 'v-edge v-edge2')
    return f'<g class="v-room {cls}">{edge}{edge2}{back}{side}{floor}</g>'


def pawn(x, y, cls='', k=1.0, z=0.0):
    """A person: a head on a rounded body, standing at (x, y)."""
    X, Y = P(x, y, z)
    w, h, r = 0.62 * S * k, 0.95 * S * k, 0.27 * S * k
    return (f'<g class="v-pawn {cls}"><rect x="{X - w / 2:.1f}" y="{Y - h:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{w / 2:.1f}"/>'
            f'<circle cx="{X:.1f}" cy="{Y - h - r * 0.75:.1f}" r="{r:.1f}"/></g>')


def box(x0, y0, x1, y1, h, cls):
    """A solid block: a desk, a lectern, a stand."""
    top = poly([P(x0, y0, h), P(x1, y0, h), P(x1, y1, h), P(x0, y1, h)], f'{cls} v-top')
    front = poly([P(x0, y1, 0), P(x1, y1, 0), P(x1, y1, h), P(x0, y1, h)], f'{cls} v-front')
    right = poly([P(x1, y0, 0), P(x1, y1, 0), P(x1, y1, h), P(x1, y0, h)], f'{cls} v-right')
    return f'<g>{front}{right}{top}</g>'


def on_back_wall(y0):
    """Draw in a back wall's own plane: u along the wall, v up, both in venue units."""
    return f'matrix({S:.3f} {S / 2:.3f} 0 {-S:.3f} {OX - y0 * S:.3f} {OY + y0 * S / 2:.3f})'


def screen(x0, x1, y0, z0, z1, cls, content, flat=''):
    """A screen on a back wall. content is drawn in the wall's own plane; flat is drawn upright, cut to the screen."""
    shape = [P(x0, y0, z0), P(x1, y0, z0), P(x1, y0, z1), P(x0, y0, z1)]
    clip = f'clip-{cls.split()[0]}'
    return (f'<g><clipPath id="{clip}"><polygon points="{pts(shape)}"/></clipPath>{poly(shape, f"v-screen {cls}")}'
            f'<g transform="{on_back_wall(y0)}" class="v-onscreen {cls}">{content}</g>'
            f'<g clip-path="url(#{clip})" class="{cls}">{flat}</g>{poly(shape, "v-bezel")}</g>')


def face(x, y0, z0, z1, k=1.0, cls='v-face'):
    """A talking head for a screen on a back wall: drawn upright, standing on the screen's lower edge."""
    X, Y = P(x, y0, z0)
    X0, Y0 = P(x - 1.5, y0, z0)
    w, r = 15.0 * k, 8.4 * k
    return (f'<g class="{cls}"><path d="M{X - w:.1f} {Y - (X - w - X0) * 0:.1f} a{w:.1f} {w * 0.86:.1f} 0 0 1 {2 * w:.1f} 0 z"/>'
            f'<circle cx="{X:.1f}" cy="{Y - w * 0.86 - r * 0.95:.1f}" r="{r:.1f}"/></g>')


def audience(x0, y0, rows, cols, dx=1.15, dy=1.35, skip=(), hot=None, cls0='v-aud'):
    out = []
    for r in range(rows):
        for c in range(cols):
            if (r, c) in skip:
                continue
            cls, k = cls0, 0.74
            if hot and (r, c) == hot[0]:
                cls, k = cls + ' ' + hot[1], 1.0
            out.append((x0 + c * dx + y0 + r * dy, pawn(x0 + c * dx, y0 + r * dy, cls, k)))
    return [p for _, p in sorted(out, key=lambda t: t[0])]


def waves(x, y, z, cls, n=3, flip=False):
    X, Y = P(x, y, z)
    arcs = []
    for i in range(1, n + 1):
        r = 8.5 * i + 5
        d = (f'M{X - r * 0.7:.1f} {Y - r * 0.7:.1f} A{r:.1f} {r:.1f} 0 0 1 {X + r * 0.7:.1f} {Y - r * 0.7:.1f}')
        arcs.append(f'<path class="v-wave w{i}" d="{d}"/>')
    return f'<g class="{cls}">{"".join(arcs)}</g>'


def bubble(x, y, z, code, cls):
    X, Y = P(x, y, z)
    return (f'<g class="v-bubble {cls}"><rect x="{X - 23:.1f}" y="{Y - 33:.1f}" width="46" height="30" rx="9"/>'
            f'<path d="M{X - 5:.1f} {Y - 4:.1f} l5 7 l5 -7 z"/>'
            f'<text x="{X:.1f}" y="{Y - 12.5:.1f}" text-anchor="middle">{code}</text></g>')


def ring(x, y, cls, r=1.1):
    """A ring on the floor around where someone stands; it pulses while its step shows."""
    X, Y = P(x, y)
    return f'<ellipse class="v-ring {cls}" cx="{X:.1f}" cy="{Y:.1f}" rx="{r * S * 1.414:.1f}" ry="{r * S * 0.707:.1f}"/>'


# Where things are (venue units). The islands stand apart so that no wall hides a neighbour's floor.
HALL_A = (0.0, 0.0, 9.0, 8.0)
HALL_B = (13.6, 0.0, 22.6, 8.0)
DOORS = (1.6, 11.6, 9.6, 16.0)
CONTROL = (13.6, 11.6, 22.2, 16.0)
WALL, LOW = 4.3, 2.7


def floor_name(x, y, text, cls):
    """A name painted on a floor, running along the room's front edge."""
    X, Y = P(x, y)
    return f'<text class="v-name {cls}" transform="matrix(1 0.5 -1 0.5 {X:.1f} {Y:.1f})">{text}</text>'


def area(cls, parts):
    """Everything of one place in one group, so that site.css can dim the places a step is not about."""
    return f'<g class="v-area {cls}">{"".join(parts)}</g>'


def svg(names):
    """names: what to paint on the floors and over the online card, already escaped:
    hall_a, hall_b, doors, control, online."""
    a, b, d, c = HALL_A, HALL_B, DOORS, CONTROL
    out = [f'<svg class="venue-svg" viewBox="0 0 {W} {H}" aria-hidden="true" focusable="false">']

    # Cables on the ground between the control room and the halls (drawn first: everything stands on them).
    # The one to Hall B leaves by the open side of the control room, so that no wall hides it.
    cable_b = [P(c[2], 12.4), P(23.0, 12.4), P(23.0, 9.8), P(20.6, 9.8), P(20.6, 8.0)]
    cable_a = [P(15.2, 11.6), P(15.2, 9.8), P(4.5, 9.8), P(4.5, 8.0)]
    out.append(f'<g class="v-area v-a2 v-cables v-s2">{line(cable_a, "v-cable")}{line(cable_b, "v-cable")}'
               f'{line(cable_a, "v-cable v-run")}{line(cable_b, "v-cable v-run")}</g>')
    # The way in: from the doors to Hall A.
    out.append(area('v-a5', [line([P(5.6, 11.6), P(5.6, 10.6), P(3.0, 10.6), P(3.0, 8.0)], 'v-path v-s5')]))

    # ---- Hall A: the remote speaker is on its screen ----
    g = [island(*a, WALL, 'v-hall v-s1'), floor_name(a[0] + 0.5, a[3] - 0.45, names['hall_a'], 'v-s1'),
         screen(a[0] + 1.9, a[0] + 7.3, a[1], 1.35, 3.85, 'v-scr-a v-s1',
                '<rect class="v-glow" x="1.9" y="1.35" width="5.4" height="2.5"/>'
                '<circle class="v-livedot" cx="6.75" cy="3.4" r="0.16"/>', face(a[0] + 4.6, a[1], 1.35, 3.85)),
         box(a[0] + 0.9, a[1] + 1.2, a[0] + 1.7, a[1] + 1.9, 1.0, 'v-desk'), pawn(a[0] + 1.3, a[1] + 1.0, 'v-staff')]
    g += audience(a[0] + 1.6, a[1] + 3.4, 3, 6, cls0='v-aud v-s1')
    out.append(area('v-a1 v-ah', g))

    # ---- Hall B: a speaker on stage, a question from a phone, translation ----
    slides = ('<rect class="v-glow" x="15.5" y="1.35" width="5.4" height="2.5"/>'
              '<rect class="v-bar" x="16.0" y="3.15" width="2.6" height="0.3"/><rect class="v-bar" x="16.0" y="2.55" width="4.2" height="0.2"/>'
              '<rect class="v-bar" x="16.0" y="2.1" width="3.6" height="0.2"/><rect class="v-bar" x="16.0" y="1.65" width="3.9" height="0.2"/>')
    ax, ay = b[0] + 1.6 + 3 * 1.15, b[1] + 3.4 + 1.35
    g = [island(*b, WALL, 'v-hall v-s3 v-s4'), floor_name(b[0] + 0.5, b[3] - 0.45, names['hall_b'], 'v-s3 v-s4'),
         screen(b[0] + 1.9, b[0] + 7.3, b[1], 1.35, 3.85, 'v-scr-b', slides),
         box(b[0] + 0.9, b[1] + 1.2, b[0] + 1.7, b[1] + 1.9, 1.0, 'v-desk'),
         pawn(b[0] + 1.3, b[1] + 1.0, 'v-speaker v-s4', 1.1), ring(ax, ay, 'v-s3'), ring(b[0] + 1.3, b[1] + 1.0, 'v-s4', 0.9)]
    g += audience(b[0] + 1.6, b[1] + 3.4, 3, 6, hot=((1, 3), 'v-asker v-s3'), cls0='v-aud v-in-b')
    g += [waves(ax, ay, 1.95, 'v-waves v-s3'), bubble(b[0] + 1.3, b[1] + 1.0, 2.3, 'IT', 'v-s4 v-from'),
          bubble(b[0] + 7.9, b[1] + 4.6, 1.5, 'EN', 'v-s4 v-to')]
    X1, Y1 = P(b[0] + 1.3, b[1] + 1.0, 2.25)
    X2, Y2 = P(b[0] + 7.9, b[1] + 4.6, 1.5)
    g.append(f'<path class="v-arc v-s4" d="M{X1 + 25:.1f} {Y1 - 18:.1f} Q{X2 + 6:.1f} {Y1 - 30:.1f} {X2:.1f} {Y2 - 36:.1f}"/>')
    out.append(area('v-a3 v-a4 v-ah', g))

    # ---- The doors: a badge is read, green ----
    sx, sy = P(d[0] + 3.6, d[1] + 2.1, 1.25)
    out.append(area('v-a5', [
        island(*d, LOW, 'v-doors v-s5'), floor_name(d[0] + 0.5, d[3] - 0.45, names['doors'], 'v-s5'),
        box(d[0] + 3.4, d[1] + 1.9, d[0] + 3.8, d[1] + 2.3, 1.25, 'v-stand'), ring(d[0] + 4.9, d[1] + 2.4, 'v-s5', 0.9),
        f'<g class="v-scan v-s5"><rect x="{sx - 14:.1f}" y="{sy - 38:.1f}" width="28" height="38" rx="6"/>'
        f'<path d="M{sx - 7:.1f} {sy - 19:.1f} l5 5.4 l9.4 -11"/></g>',
        pawn(d[0] + 4.9, d[1] + 2.4, 'v-guest v-s5', 1.1), pawn(d[0] + 6.3, d[1] + 2.6, 'v-aud'), pawn(d[0] + 7.4, d[1] + 3.5, 'v-aud')]))

    # ---- The control room: one desk, every hall on its wall ----
    tiles = ''.join(f'<rect class="v-tile t{i}" x="{c[0] + 1.3 + (i % 3) * 2.3:.2f}" y="{0.75 + (i // 3) * 0.9:.2f}" width="2.1" height="0.74"/>'
                    for i in range(6))
    out.append(area('v-a2', [
        island(*c, LOW, 'v-control v-s2'), floor_name(c[0] + 0.4, c[3] - 0.45, names['control'], 'v-s2'),
        f'<g transform="{on_back_wall(c[1])}" class="v-multi v-s2">{tiles}</g>', ring(c[0] + 3.0, c[1] + 2.0, 'v-s2', 0.9),
        pawn(c[0] + 3.0, c[1] + 2.0, 'v-op v-s2', 1.1), box(c[0] + 1.6, c[1] + 2.5, c[0] + 4.6, c[1] + 3.3, 0.85, 'v-desk')]))

    # ---- Online: the people who are not in the building ----
    ox, oy = 28, 34
    tx, ty = P(a[0] + 2.2, a[1], 3.2)
    out.append(area('v-a1', [
        f'<text class="v-name v-flat v-s1" x="{ox + 2}" y="{oy - 10}">{names["online"]}</text>',
        f'<g class="v-online v-s1"><rect class="v-card" x="{ox}" y="{oy}" width="206" height="96" rx="14"/>'
        f'<g class="v-vt v-remote"><rect x="{ox + 12}" y="{oy + 14}" width="86" height="68" rx="8"/>'
        f'<circle cx="{ox + 55}" cy="{oy + 40}" r="11"/><path d="M{ox + 33} {oy + 74} a22 20 0 0 1 44 0 z"/></g>'
        f'<g class="v-vt"><rect x="{ox + 108}" y="{oy + 14}" width="40" height="31" rx="6"/><circle cx="{ox + 128}" cy="{oy + 27}" r="5"/></g>'
        f'<g class="v-vt"><rect x="{ox + 154}" y="{oy + 14}" width="40" height="31" rx="6"/><circle cx="{ox + 174}" cy="{oy + 27}" r="5"/></g>'
        f'<g class="v-vt"><rect x="{ox + 108}" y="{oy + 51}" width="40" height="31" rx="6"/><circle cx="{ox + 128}" cy="{oy + 64}" r="5"/></g>'
        f'<g class="v-vt"><rect x="{ox + 154}" y="{oy + 51}" width="40" height="31" rx="6"/><circle cx="{ox + 174}" cy="{oy + 64}" r="5"/></g></g>',
        f'<path class="v-link v-s1" d="M{ox + 206} {oy + 52} C{ox + 280} {oy + 52} {tx - 60:.1f} {ty - 46:.1f} {tx:.1f} {ty:.1f}"/>']))
    out.append('</svg>')
    return ''.join(out)
