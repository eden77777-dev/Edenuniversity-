"""Permanently embed your logo into index.html.
Usage: python embed-logo.py path/to/your-logo.png
Run it once, then commit index.html. The logo image file is not needed afterwards."""
import base64, mimetypes, re, sys

if len(sys.argv) != 2:
    sys.exit("Usage: python embed-logo.py path/to/your-logo.png")

path = sys.argv[1]
mime = mimetypes.guess_type(path)[0] or "image/png"
data = base64.b64encode(open(path, "rb").read()).decode()
new = '/*LOGO_START*/const LOGO = "data:%s;base64,%s";/*LOGO_END*/' % (mime, data)

html = open("index.html", encoding="utf-8").read()
html, n = re.subn(r"/\*LOGO_START\*/.*?/\*LOGO_END\*/", lambda m: new, html, flags=re.S)
if n != 1:
    sys.exit("Logo markers not found in index.html")
open("index.html", "w", encoding="utf-8").write(html)
print("Logo embedded in index.html")
