"""Simple, consistent illustrations of yoga poses (soft pictogram style).

Each drawing: 240x150 viewBox, a soft sand shape behind, the figure in ink with rounded limbs,
and one small clay leaf. Colours come from the page's theme, so they work in dark mode too.
"""

LIMB = 'fill="none" stroke="currentColor" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"'
BLOB = "M34 118C22 78 64 34 122 36s100 28 90 72-68 34-108 30S40 150 34 118Z"
LEAF = ('<g fill="none" stroke="var(--acc)" stroke-width="1.8" stroke-linecap="round">'
        '<path d="M204 30c-7 5-9 12-6 19M204 30c7 3 9 10 6 17M198 43c5 0 9-3 11-8"/></g>')
FLOOR = '<path d="M28 128H212" stroke="currentColor" stroke-width="1.6" opacity=".35" fill="none"/>'


def draw(body, label, extra=""):
    return (f'<svg viewBox="0 0 240 150" role="img" aria-label="{label}" class="pose" style="color:var(--ink)">'
            f'<path d="{BLOB}" fill="var(--mist)"/>{FLOOR}{extra}<g {LIMB}>{body}</g>{LEAF}</svg>')


def head(x, y, r=10):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="currentColor" stroke="none"/>'


SEATED = draw('''
<path d="M120 52V88" stroke-width="13"/>
<path d="M112 56L96 76L84 98"/><path d="M128 56L144 76L156 98"/>
<path d="M120 98L84 106L132 114"/><path d="M120 98L156 106L108 114"/>''',
 "Illustration of someone sitting cross-legged, breathing", head(120, 36))

CHILD = draw('''
<path d="M160 106C150 82 116 82 100 108" stroke-width="13"/>
<path d="M98 112L48 121"/>
<path d="M160 106L120 122L170 124"/>''',
 "Illustration of someone resting in child's pose", head(86, 115, 9))

LEGS_WALL = draw('''
<path d="M60 117H156" stroke-width="13"/>
<path d="M158 116L172 42"/>
<path d="M78 120L108 125"/>''',
 "Illustration of someone lying with their legs up the wall",
 head(46, 115, 9) + '<path d="M190 128V22" stroke="currentColor" stroke-width="1.6" opacity=".35"/>')

BRIDGE = draw('''
<path d="M58 118L116 84" stroke-width="13"/>
<path d="M118 84L152 80L160 124"/>
<path d="M64 122L110 125"/>''',
 "Illustration of someone in bridge pose, hips lifted", head(42, 115, 9))

TREE = draw('''
<path d="M120 50V84" stroke-width="13"/>
<path d="M112 52L98 28L117 6"/><path d="M128 52L142 28L123 6"/>
<path d="M118 84L117 124"/>
<path d="M124 86L152 98L124 108"/>''',
 "Illustration of someone balancing in tree pose", head(120, 36))

LAPTOP = draw('''
<path d="M88 52V88" stroke-width="13"/>
<path d="M80 56L64 76L52 98"/><path d="M96 56L112 76L124 98"/>
<path d="M88 98L52 106L100 114"/><path d="M88 98L124 106L76 114"/>''',
 "Illustration of someone practising yoga in front of a laptop",
 head(88, 36) + '<g fill="none" stroke="currentColor" stroke-width="4" stroke-linejoin="round" stroke-linecap="round">'
 '<path d="M158 124L164 86H206L200 124Z"/><path d="M150 124H212"/></g>'
 '<path d="M178 98L190 105L178 112Z" fill="var(--acc)"/>')
