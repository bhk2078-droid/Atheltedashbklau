"""Bake data.json into index.html so the page also works as a single file."""
import json, pathlib
root = pathlib.Path(__file__).parent
data = json.loads((root / "data.json").read_text())
html = (root / "src" / "index.template.html").read_text()
out = html.replace("/*__DATA__*/", json.dumps(data, separators=(",", ":")).replace("</", "<\\/"))
(root / "index.html").write_text(out)
print("index.html written,", len(out), "bytes, data as of", data["as_of"])
