"""Build the public website into _site/ (deployed by GitHub Pages).

Usage: python research/build_site.py . [--staging]
  --staging adds a "BẢN THỬ NGHIỆM" banner and a [Staging] title prefix.

Input: index.html (Artifact-format page, no <html>/<head>/<body>), data.js, deliverables/.
Output: _site/index.html (full HTML document, loads data.js), _site/data.js,
        _site/tai-ve/* (CSV/JSON/standalone HTML downloads), _site/.nojekyll
"""
import os, shutil, sys

args = [a for a in sys.argv[1:] if not a.startswith("--")]
STAGING = "--staging" in sys.argv
root = args[0] if args else "."
out = os.path.join(root, "_site")

STAGING_FLAG = (
    '<div role="note" style="background:#1e293b;color:#fff;font:600 13px/1.4 system-ui,sans-serif;'
    'text-align:center;padding:6px 16px">BẢN THỬ NGHIỆM (staging) — chưa phải bản chính thức. '
    '<a href="../" style="color:#fff;text-decoration:underline">Mở bản chính thức</a></div>'
)

SITE_HEAD = """<meta property="og:type" content="website">
<meta property="og:locale" content="vi_VN">
<meta property="og:title" content="Pháp luật y tế & bảo hiểm y tế — 11 quốc gia Đông Nam Á">
<meta property="og:description" content="Báo cáo tương tác của Viện Gút: khung pháp lý, khám chữa bệnh, bảo hiểm & tài chính y tế; mỗi nhận định có mã nguồn và mức xác minh A/B/C/D.">
<meta name="robots" content="noindex, nofollow">"""

lines = open(os.path.join(root, "index.html"), encoding="utf-8").read().split("\n")
end = next(i for i, l in enumerate(lines) if l.strip() == "</style>")
head = "\n".join(lines[: end + 1])
body = "\n".join(lines[end + 1 :])
assert body.count('<script src="data.js"></script>') == 1, "index.html must load data.js exactly once"
if STAGING:
    head = head.replace("<title>", "<title>[Staging] ", 1)
    body = STAGING_FLAG + "\n" + body

html = (
    '<!doctype html>\n<html lang="vi">\n<head>\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
    + SITE_HEAD + "\n" + head + "\n</head>\n<body>\n" + body + "\n</body>\n</html>\n"
)

if os.path.isdir(out):
    shutil.rmtree(out)
os.makedirs(os.path.join(out, "tai-ve"))
open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(html)
shutil.copy(os.path.join(root, "data.js"), os.path.join(out, "data.js"))
open(os.path.join(out, ".nojekyll"), "w").close()
for name in sorted(os.listdir(os.path.join(root, "deliverables"))):
    shutil.copy(os.path.join(root, "deliverables", name), os.path.join(out, "tai-ve", name))
print("built", out, len(html), "bytes")
