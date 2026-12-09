"""Convert the Markdown documentation to HTML pages in the build folder.

Windows has no default program for .md files, so the installer shortcuts
open these HTML pages in the browser instead.

Usage: python tools/docs_to_html.py DIST_DIR
"""
import html
import re
import shutil
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
ROOT_PAGES = ("README.md", "RELEASE_NOTES.md", "THIRD_PARTY_NOTICES.md")

STYLE = """
body { font: 15px/1.55 "Segoe UI", Arial, sans-serif; color: #1f2328; max-width: 960px; margin: 2em auto; padding: 0 1.5em; }
h1, h2 { border-bottom: 1px solid #d0d7de; padding-bottom: .3em; }
a { color: #0969da; }
code { font: 13px Consolas, "Cascadia Mono", monospace; background: #f3f4f6; padding: .1em .3em; border-radius: 4px; }
pre { background: #f6f8fa; padding: 1em; overflow-x: auto; border-radius: 6px; }
pre code { background: none; padding: 0; }
table { border-collapse: collapse; margin: 1em 0; }
th, td { border: 1px solid #d0d7de; padding: .35em .7em; text-align: left; vertical-align: top; }
th { background: #f6f8fa; }
blockquote { margin: 1em 0; padding: 0 1em; color: #59636e; border-left: 4px solid #d0d7de; }
img { max-width: 100%; }
"""

# Relative links to other Markdown pages, with or without an anchor.
MD_LINK = re.compile(r'href="(?![a-z]+:)([^"#]*)\.md(#[^"]*)?"')


def convert(source: Path, target: Path) -> None:
    text = source.read_text(encoding="utf-8")
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "toc", "sane_lists"])
    body = MD_LINK.sub(lambda m: f'href="{m.group(1)}.html{m.group(2) or ""}"', body)
    heading = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    title = html.escape(heading.group(1).strip() if heading else source.stem)
    target.write_text(
        f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>{title}</title>\n'
        f"<style>{STYLE}</style>\n</head>\n<body>\n{body}\n</body>\n</html>\n",
        encoding="utf-8",
    )


def main(argv: list[str]) -> int:
    dist = Path(argv[1])
    docs = dist / "docs"
    docs.mkdir(parents=True, exist_ok=True)
    for source in sorted((ROOT / "docs").glob("*.md")):
        convert(source, docs / f"{source.stem}.html")
    for name in ROOT_PAGES:
        convert(ROOT / name, dist / f"{Path(name).stem}.html")
    shutil.copytree(ROOT / "docs" / "comparison", docs / "comparison", dirs_exist_ok=True)
    print(f"[INFO] HTML documentation written to {dist}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
