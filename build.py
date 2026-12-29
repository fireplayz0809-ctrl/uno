"""Puts the font and pictures inside src/index.html and writes family-hotel-picker.html."""
import base64, hashlib, pathlib, re
root = pathlib.Path(__file__).parent
types = {".webp": "image/webp", ".woff2": "font/woff2"}

def inline(match):
    path = root / "src" / "assets" / match.group(1)
    data = base64.b64encode(path.read_bytes()).decode()
    return f"data:{types[path.suffix]};base64,{data}"

html = (root / "src" / "index.html").read_text(encoding="utf-8")
html = re.sub(r"\{\{asset:([\w.-]+)\}\}", inline, html)
# The page's security policy only allows a script with this exact fingerprint.
script = re.search(r"<script>(.*?)</script>", html, re.S).group(1)
digest = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
html = html.replace("{{script-hash}}", "sha256-" + digest)
(root / "family-hotel-picker.html").write_text(html, encoding="utf-8")
print("Built family-hotel-picker.html")
