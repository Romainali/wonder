"""Locate short textual anchors in contemporary reporting and later editions."""
import argparse
import re
import subprocess
from html.parser import HTMLParser

class VisibleText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.hidden = 0

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "style", "noscript", "svg"}:
            self.hidden += 1

    def handle_endtag(self, tag):
        if tag in {"script", "style", "noscript", "svg"}:
            self.hidden -= 1

    def handle_data(self, data):
        if not self.hidden:
            self.parts.append(data)

def check(url, phrases):
    parser = VisibleText()
    data = subprocess.check_output(["curl", "-fsSL", "--max-time", "40", url])
    parser.feed(data.decode("utf-8", errors="replace"))
    words = re.sub(r"\s+", " ", " ".join(parser.parts)).casefold()
    for phrase in phrases:
        if phrase.casefold() not in words:
            raise SystemExit(f"Missing {phrase!r} at {url}")
    print("PASS", url, len(phrases), "text anchors")

groups = {
    "star": [
        ("https://www.irishtimes.com/news/name-killer-say-nepal-royal-family-survivors-1.311814",
         ["Thu Jun 07 2001", "facts that I have been able to gather",
          "believe that Dipendra", "Neer Shah", "Star news channel yesterday"]),
        ("https://www.latimes.com/archives/la-xpm-2001-jun-07-mn-7514-story.html",
         ["June 7, 2001", "independent Star TV by Neer Shah"]),
    ],
    "june7": [
        ("http://news.bbc.co.uk/1/hi/world/south_asia/1375616.stm",
         ["7 June, 2001", "other person than Crown Prince Dipendra",
          "Maheswar Kumar Singh told the BBC", "heard the remainder"]),
        ("https://transcripts.cnn.com/show/lt/date/2001-06-07/segment/15",
         ["Aired June 07, 2001", "SHAHI:", "I heard people say",
          "Crown Prince Dipendra, who committed this murder"]),
        ("https://www.theguardian.com/world/2001/jun/14/nepal",
         ["14 Jun 2001", "panel investigating", "today blamed"]),
    ],
    "phone": [
        ("https://nepalitimes.com/1-june-2001-fvoqirmw",
         ["it was personal", "would not like to talk about it",
          "chaired by House Speaker"]),
        ("https://www.raonline.ch/pages/story/np/npstory22h.html",
         ["there was a close relationship", "personal affair",
          "Chief Justice Keshav Prasad Upadhyaya as Chairman"]),
    ],
}
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("group", choices=groups)
    for url, phrases in groups[parser.parse_args().group]:
        check(url, phrases)
