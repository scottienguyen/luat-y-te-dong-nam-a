"""Contrast proof for the round-2 tokens in .ui-pipeline/1-design.md.

Run:  python .ui-pipeline/contrast_proof.py
Exit 0 = every pair passes. Uses ui-ux-pro-max/scripts/contrast.py for the
core --check audit and its ratio() for every other role pair the round-2
design allows (15 light roles, 15 dark roles). Keep the hex values here
identical to the :root block in 1-design.md.

Round 2 removed the grade-*, st-*, pillar-*, zebra, row-hover, primary-soft,
accent-soft, on-accent and focus roles. If a later stage reintroduces a
colour pair, add it here (and to 1-design.md) first.
"""
import importlib.util
import subprocess
import sys

CONTRAST = r"C:\Users\ADMIN\.claude\skills\ui-ux-pro-max\scripts\contrast.py"

L = {
    "bg": "#F5F7FA", "surface": "#FFFFFF", "subtle": "#EDF1F5",
    "text": "#0E1B2C", "muted": "#475467",
    "border": "#D3DAE3", "border-strong": "#7B8796",
    "primary": "#1B3A6B", "primary-hover": "#13294D", "on-primary": "#FFFFFF",
    "accent": "#0B7268", "accent-hover": "#085A52",
    "warn": "#8A4B00", "warn-soft": "#FDF1DC", "warn-border": "#B86E00",
}
D = {
    "bg": "#0D1520", "surface": "#16222F", "subtle": "#1D2B3B",
    "text": "#E6EDF5", "muted": "#A7B3C2",
    "border": "#2C3B4D", "border-strong": "#6B7A8C",
    "primary": "#8EB4F0", "primary-hover": "#B3CDF5", "on-primary": "#0D1520",
    "accent": "#5CCFC0", "accent-hover": "#86DDD2",
    "warn": "#F0B35A", "warn-soft": "#3A2A10", "warn-border": "#C98A2E",
}

CORE = [
    f"bg={L['bg']}", f"surface={L['surface']}", f"text={L['text']}",
    f"muted={L['muted']}", f"border={L['border']}", f"primary={L['primary']}",
    f"on_primary={L['on-primary']}", f"accent={L['accent']}",
    f"dark_bg={D['bg']}", f"dark_surface={D['surface']}",
    f"dark_text={D['text']}", f"dark_primary={D['primary']}",
]

TEXT = 4.5  # any text, tag label, link, tab label, KPI number
UI = 3.0    # meaningful non-text: input edges, active-tab bar, focus ring, warn tag edge

# (foreground role, background role, minimum, where it is used)
RULES = [
    # text roles on every background they may sit on
    ("text", "bg", TEXT, "body / headings on page"),
    ("text", "surface", TEXT, "body on cards, tables"),
    ("text", "subtle", TEXT, "table header, selected country row, row hover"),
    ("text", "warn-soft", TEXT, "text inside an unverified note"),
    ("muted", "bg", TEXT, "secondary text on page"),
    ("muted", "surface", TEXT, "secondary text in tables"),
    ("muted", "subtle", TEXT, "secondary text in header / hover row"),
    ("muted", "warn-soft", TEXT, "secondary text inside an unverified note"),
    # brand
    ("primary", "bg", TEXT, "active tab label, KPI numbers on page"),
    ("primary", "surface", TEXT, "active sub-tab label, block letters"),
    ("primary", "subtle", TEXT, "selected country in rail"),
    ("on-primary", "primary", TEXT, "primary button label"),
    ("on-primary", "primary-hover", TEXT, "primary button hover"),
    ("accent", "bg", TEXT, "links / citations on page"),
    ("accent", "surface", TEXT, "links / citations on cards"),
    ("accent", "subtle", TEXT, "links in table header / hover row / row flash"),
    ("accent", "warn-soft", TEXT, "citation link inside an unverified note"),
    ("accent-hover", "surface", TEXT, "link hover"),
    ("accent-hover", "subtle", TEXT, "link hover in hover row"),
    # amber = unverified only
    ("warn", "bg", TEXT, "'Chưa xác minh' text on page"),
    ("warn", "surface", TEXT, "'Chưa xác minh' text in tables"),
    ("warn", "subtle", TEXT, "'Chưa xác minh' text in hover row"),
    ("warn", "warn-soft", TEXT, "unverified tag label"),
    # meaningful non-text
    ("border-strong", "surface", UI, "input / select edge, neutral tag edge"),
    ("border-strong", "bg", UI, "input edge on page"),
    ("border-strong", "subtle", UI, "input edge in toolbar band"),
    ("primary", "surface", UI, "active tab / sub-tab 3px bar"),
    ("accent", "surface", UI, "focus ring"),
    ("accent", "bg", UI, "focus ring on page"),
    ("accent", "subtle", UI, "focus ring on subtle"),
    ("accent", "warn-soft", UI, "focus ring inside unverified note"),
    ("warn-border", "surface", UI, "unverified tag edge"),
    ("warn-border", "warn-soft", UI, "unverified note left rule"),
    # stage 5 (round 2) — rendered pairs found in the shipped page that were not listed above
    ("warn-border", "bg", UI, "View 4 'chưa xác minh' disclosure rule and legend tag edge, both on the page"),
    ("warn-border", "subtle", UI, "D-grade / unverified tag edge in a hovered or flashed library row"),
    ("primary-hover", "subtle", TEXT, ".btn hover label (subtle fill)"),
    ("text", "selection", TEXT, "::selection = color-mix(primary 18%, surface)"),
]


def _mix(fg, bg, t):
    """color-mix(in srgb, fg t, bg) as #RRGGBB."""
    a = [int(fg[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(bg[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x * t + y * (1 - t)):02X}" for x, y in zip(a, b))


for _tok in (L, D):
    _tok["selection"] = _mix(_tok["primary"], _tok["surface"], 0.18)

# decorative hairlines: only need to be visible (checker rule: border vs surface >= 1.15)
HAIRLINES = [("border", "surface", 1.15), ("border", "bg", 1.10)]


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    core = subprocess.run([sys.executable, CONTRAST, "--check", *CORE])
    spec = importlib.util.spec_from_file_location("contrast", CONTRAST)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    fails = 0
    n = 0
    lowest = {}
    for theme, tok in (("L", L), ("D", D)):
        print(f"## {theme} role pairs")
        for fg, bg, minimum, where in RULES + [(a, b, m, "hairline") for a, b, m in HAIRLINES]:
            r = mod.ratio(tok[fg], tok[bg])
            ok = r >= minimum
            n += 1
            fails += 0 if ok else 1
            key = (theme, "text" if minimum == TEXT else "ui" if minimum == UI else "line")
            if key not in lowest or r < lowest[key][0]:
                lowest[key] = (r, f"{fg}/{bg}")
            print(f"  [{'PASS' if ok else 'FAIL'}] {fg} {tok[fg]} on {bg} {tok[bg]}: {r:.2f}:1 (min {minimum}) — {where}")
    print(f"## role pairs: {n} checked, {fails} FAIL")
    for k in sorted(lowest):
        print(f"   lowest {k[0]} {k[1]}: {lowest[k][1]} {lowest[k][0]:.2f}:1")
    sys.exit(1 if (fails or core.returncode) else 0)


if __name__ == "__main__":
    main()
