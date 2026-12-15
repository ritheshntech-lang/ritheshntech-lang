"""Shared SVG design tokens and atomic output; no third-party dependencies."""
from html import escape
from pathlib import Path
from tempfile import NamedTemporaryFile
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
THEMES = {
    "dark": ("#0D1421", "#34445B", "#F4F7FB", "#B4C1D4", "#1D2B3D",
             ("#5EEAD4", "#93C5FD", "#C4B5FD", "#FCD68A")),
    "light": ("#F8FAFC", "#C8D4E2", "#0F172A", "#45566C", "#E9EFF5",
              ("#00685D", "#1856A3", "#673BB0", "#80550B")),
}

def label(x, y, value, fill, size=20, weight=500, anchor="start"):
    return (f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{escape(str(value))}</text>')

def box(x, y, w, h, fill, radius=10):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}"/>'

def frame(height, theme, inner, desc, defs=""):
    bg, edge, *_ = theme
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="760" height="{height}" viewBox="0 0 760 {height}" role="img" aria-label="{escape(desc,quote=True)}">'
            f'<title>{escape(desc)}</title><defs>{defs}</defs>'
            f'<rect x=".5" y=".5" width="759" height="{height-1}" rx="20" fill="{bg}" stroke="{edge}"/>'
            f'<g font-family="system-ui, -apple-system, Segoe UI, sans-serif">{inner}</g></svg>\n')

def atomic_svg(path, data):
    ElementTree.fromstring(data)
    if path.is_file() and path.read_text(encoding="utf-8")==data:
        return False
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=None
    try:
        with NamedTemporaryFile("w",dir=path.parent,delete=False,encoding="utf-8") as handle:
            tmp=Path(handle.name)
            handle.write(data)
        tmp.replace(path)
    finally:
        if tmp is not None:
            tmp.unlink(missing_ok=True)
    return True
