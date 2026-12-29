"""Puts the font and pictures inside src/index.html and writes index.html."""
import base64, pathlib, re
root = pathlib.Path(__file__).parent
types = {".webp": "image/webp", ".woff2": "font/woff2"}

def inline(match):
    path = root / "src" / "assets" / match.group(1)
    data = base64.b64encode(path.read_bytes()).decode()
    return f"data:{types[path.suffix]};base64,{data}"

html = (root / "src" / "index.html").read_text(encoding="utf-8")
html = re.sub(r"\{\{asset:([\w.-]+)\}\}", inline, html)
(root / "index.html").write_text(html, encoding="utf-8")
print("Built index.html")
