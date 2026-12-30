"""Validate the public profile's local assets and pinned gallery links offline."""
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Profile(HTMLParser):
    def __init__(self):
        super().__init__()
        self.anchor = None
        self.gallery = set()

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag == "a":
            self.anchor = data.get("href")
        if tag != "img":
            return
        src = data["src"]
        if not data.get("alt", "").strip():
            raise ValueError(f"Image needs alt text: {src}")
        if src.startswith("https://"):
            match = re.fullmatch(
                r"https://raw\.githubusercontent\.com/minagayid/([\w.-]+)/[0-9a-f]{40}/.+", src
            )
            if not match or self.anchor != f"https://github.com/minagayid/{match[1]}":
                raise ValueError(f"Check gallery link and pinned image: {src}")
            self.gallery.add(match[1])
        elif not (ROOT / src).is_file():
            raise FileNotFoundError(src)

    def handle_endtag(self, tag):
        if tag == "a":
            self.anchor = None


if __name__ == "__main__":
    parser = Profile()
    parser.feed((ROOT / "README.md").read_text(encoding="utf-8"))
    parser.close()
    if not parser.gallery:
        raise ValueError("Missing project gallery")
    print("Checked local images and gallery links for", sorted(parser.gallery))
