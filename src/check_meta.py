"""Meta hygiene guard, run at the end of every build.

For every indexable page (robots not noindex) it checks:
  - <title> is 50 to 60 characters
  - meta description is 140 to 155 characters
  - one self-referencing canonical URL
  - Open Graph (title, description, url, image) and Twitter card tags
  - exactly one <h1>
Exits with a non-zero status if any page fails, so a broken title never ships.
"""
import glob
import os
import re
import sys
from html.parser import HTMLParser

SITE = "https://siscodigital.com"


class _Head(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title, self.in_title = "", False
        self.meta, self.prop = {}, {}
        self.canon = None
        self.h1_count, self.in_h1 = 0, False

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == "title":
            self.in_title = True
        elif tag == "meta":
            if "name" in d:
                self.meta[d["name"].lower()] = d.get("content", "")
            if "property" in d:
                self.prop[d["property"].lower()] = d.get("content", "")
        elif tag == "link" and d.get("rel") == "canonical":
            self.canon = d.get("href")
        elif tag == "h1":
            self.h1_count += 1
            self.in_h1 = True

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if tag == "h1":
            self.in_h1 = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data


def check(root):
    failures = []
    for path in sorted(glob.glob(os.path.join(root, "**", "*.html"), recursive=True)):
        rel = os.path.relpath(path, root)
        if rel.startswith("src") or re.match(r"google[0-9a-f]+\.html$", rel):
            continue
        text = open(path, encoding="utf-8").read()
        p = _Head()
        p.feed(text)
        if "noindex" in p.meta.get("robots", ""):
            continue
        url = SITE + ("/" if rel == "index.html" else "/" + rel.replace("index.html", ""))
        title = p.title.strip()
        desc = p.meta.get("description", "")
        problems = []
        if not 50 <= len(title) <= 60:
            problems.append(f"title {len(title)} chars")
        if not 140 <= len(desc) <= 155:
            problems.append(f"description {len(desc)} chars")
        if p.canon != url:
            problems.append(f"canonical {p.canon} != {url}")
        for key in ("og:title", "og:description", "og:url", "og:image"):
            if not p.prop.get(key):
                problems.append(f"missing {key}")
        if not p.meta.get("twitter:card"):
            problems.append("missing twitter:card")
        if p.h1_count != 1:
            problems.append(f"{p.h1_count} h1 tags")
        if problems:
            failures.append((rel, problems))
    return failures


def run(root):
    failures = check(root)
    for rel, problems in failures:
        print(f"META FAIL {rel}: " + "; ".join(problems))
    if failures:
        print(f"{len(failures)} page(s) failed the meta check")
        sys.exit(1)
    print("meta check: all indexable pages pass")


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
