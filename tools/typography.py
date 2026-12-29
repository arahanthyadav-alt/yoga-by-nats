"""Smart typography for visible text: curly apostrophes and quotes, in HTML text and in quoted JS copy.

Run after building pages:  python3 tools/typography.py
Only text between tags is changed (never inside <script>, <style> or attributes), except
apostrophes between letters inside scripts, which are always copy (e.g. You're).
"""
import re, glob

def smart_text(t):
    t = re.sub(r"(\w)'(\w)", "\\1\u2019\\2", t)            # don't, Natasha's
    t = re.sub(r"(\s|^|\()'", "\\1\u2018", t)               # opening single
    t = t.replace("'", "\u2019")                             # remaining = closing / apostrophe
    t = re.sub(r'(^|[\s(\[])"', "\\1\u201c", t)             # opening double
    t = t.replace('"', "\u201d")
    return t

def process(html):
    out, i = [], 0
    for m in re.finditer(r"<script\b.*?</script>|<style\b.*?</style>|<[^>]+>", html, re.S):
        out.append(smart_text(html[i:m.start()]))
        chunk = m.group(0)
        if chunk.startswith("<script") and "application/ld+json" not in chunk:
            chunk = re.sub(r"([A-Za-z])'([a-z])", "\\1\u2019\\2", chunk)
        out.append(chunk); i = m.end()
    out.append(smart_text(html[i:]))
    return "".join(out)

if __name__ == "__main__":
    for f in ["index.html"] + glob.glob("*/index.html"):
        s = open(f).read(); n = process(s)
        if n != s: open(f, "w").write(n); print("updated", f)
