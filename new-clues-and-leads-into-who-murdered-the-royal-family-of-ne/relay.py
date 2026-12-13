"""Check how Suraj Shamsher Rana's June 6 account reached two newspapers."""
import re
import subprocess
from html.parser import HTMLParser

class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript", "svg"):
            self.skip += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "svg"):
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)

sources = [
    ("https://www.deseret.com/2001/6/6/19590058/crown-prince-was-killer-kin-of-nepal-queen-says/",
     ["June 6, 2001", "By Associated Press", "given to The Associated Press",
      "Suraj Shamsher Rana, who was not present", "spoke to survivors"]),
    ("https://www.independent.co.uk/news/world/asia/queen-s-brother-tells-how-crown-prince-ran-amok-9222887.html",
     ["Suraj Shamsher Rana", "spoken to several survivors",
      "account to the Associated Press"]),
]
for url, markers in sources:
    page = subprocess.check_output(["curl", "-fsSL", "--max-time", "45", url])
    parser = Text()
    parser.feed(page.decode("utf-8", errors="replace"))
    body = re.sub(r"\s+", " ", " ".join(parser.parts)).casefold()
    missing = [marker for marker in markers if marker.casefold() not in body]
    if missing:
        raise SystemExit(f"{url}: missing {missing}")
    print(f"PASS {url} ({len(markers)} source and provenance markers)")
