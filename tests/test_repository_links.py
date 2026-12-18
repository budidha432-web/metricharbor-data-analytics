"""Check that local Markdown and HTML links point to files in this repository."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]


def is_external(target: str) -> bool:
    parsed = urlparse(target)
    return bool(parsed.scheme or parsed.netloc) or target.startswith("mailto:")


class LocalLinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = []

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in {"href", "src"} and value:
                self.targets.append(value)


class RepositoryLinkTests(unittest.TestCase):
    def test_markdown_local_links_resolve(self):
        failures = []
        for document in ROOT.rglob("*.md"):
            if ".git" in document.parts:
                continue
            source = re.sub(r"```.*?```", "", document.read_text(encoding="utf-8"), flags=re.S)
            for target in re.findall(r"!?[[^]]*\](([^)]+)\)", source):
                target = target.strip().split()[0].strip("<>")
                if not target or is_external(target) or target.startswith("#"):
                    continue
                path = unquote(target.split("#", 1)[0])
                if not path:
                    continue
                resolved = (document.parent / path).resolve()
                if not resolved.exists():
                    failures.append(f"{document.relative_to(ROOT)} -> {target}")
        self.assertEqual(failures, [], "Broken local Markdown links:\n" + "\n".join(failures))

    def test_html_local_links_resolve(self):
        failures = []
        for document in [ROOT / "index.html", ROOT / "dashboard-demo.html"]:
            parser = LocalLinkParser()
            parser.feed(document.read_text(encoding="utf-8"))
            for target in parser.targets:
                if is_external(target) or target.startswith("#"):
                    continue
                path = unquote(target.split("#", 1)[0])
                if not path:
                    continue
                resolved = (document.parent / path).resolve()
                if not resolved.exists():
                    failures.append(f"{document.relative_to(ROOT)} -> {target}")
        self.assertEqual(failures, [], "Broken local HTML links:\n" + "\n".join(failures))


if __name__ == "__main__":
    unittest.main()
