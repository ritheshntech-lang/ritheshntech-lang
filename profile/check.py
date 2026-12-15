"""Validate README's local links, alternate themes, and SVG safety."""
from html.parser import HTMLParser
import re
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET
from design import ROOT

class Images(HTMLParser):
    def __init__(self):
        super().__init__()
        self.src=[]
    def handle_starttag(self,tag,attributes):
        attrs=dict(attributes)
        if tag=="img":
            assert attrs.get("alt","").strip(), "Missing image description"
            self.src.append(attrs["src"])
        if tag=="source":
            assert attrs["media"]=="(prefers-color-scheme: dark)"
            self.src.append(attrs["srcset"])
        if tag in ("script","iframe"):
            raise ValueError("Unsupported GitHub profile markup")

def check():
    readme=(ROOT/"README.md").read_text()
    images=Images()
    images.feed(readme)
    assert len(set(images.src))==18
    for ref in images.src:
        assert re.fullmatch(r"cards/[a-z-]+\.svg",ref)
        assert (ROOT/ref).is_file(), ref
    assert {path.replace("-light.svg","") for path in images.src if "-light.svg" in path}=={path.replace("-dark.svg","") for path in images.src if "-dark.svg" in path}
    for path in (ROOT/"cards").glob("*.svg"):
        data=path.read_text()
        assert len(data.encode())<220000, path.name
        root=ET.fromstring(data)
        assert root.tag.endswith("}svg") and root.get("viewBox"), path.name
        assert root.attrib.get("aria-label"), path.name
        for el in root.iter():
            assert el.tag.rsplit("}",1)[-1] not in {"script","foreignObject"},path.name
            for k,v in el.attrib.items():
                if k.endswith("href"):
                    assert v.startswith(("#","data:image/jpeg;base64,")),path.name
    refs=set(re.findall(r'\]\(([^)]+)\)|href="([^"]+)"',readme))
    slug=lambda s: re.sub(r"[^\w-]","",s.lower().replace(" ","-"))
    headings={slug(line.split(" ",1)[1]) for line in readme.splitlines() if re.match(r"^#{1,6} ",line)}
    for ref in (a or b for a,b in refs):
        p=urlsplit(ref)
        if p.scheme:
            assert p.scheme=="https" and p.hostname in {"github.com","ritheshntech-lang.github.io","www.linkedin.com"},ref
        elif ref.startswith("#"):
            assert p.fragment in headings,ref
        else:
            assert (ROOT/p.path).is_file(),ref
    print("Valid: 18 themed README image references, local links, and safe SVG markup.")

if __name__=="__main__":
    check()
