"""Verify the exact editions and print the page locations for visual inspection."""
import hashlib
import subprocess

editions = [
    ("https://www.sebi.gov.in/takeover/ndtvlof.pdf",
     "dc0792d41dd804ef6c854a1ea9c15ecac00f1b2f2e9b6290f660c3abdba09e68",
     [(23,"NDTV and STAR News production agreement dates and programme provenance")]),
    ("https://archivenepal.s3.amazonaws.com/digitalhimalaya/collections/journals/mulyankan/pdf/Mulyankan_18_88.pdf",
     "679bcf98981ec4f577a9d8a8c9428183ca615d1cea1fe2434a3ad993fa040905",
     [(3,"issue contents and date"), (12,"article opening"), (14,"byline and source credit at bottom right")]),
    ("https://www.martinchautari.org.np/storage/files/sinhas-vol7-no1-rama-parajuli.pdf",
     "3b167cca0eaae09c6a46e018ae7894a8c10b7ca324ac2f0e560a990ce328707d",
     [(25,"printed p. 199, footnote 2 and first finding"), (27,"printed p. 201, end of finding 5 and beginning of finding 6"),
      (33,"printed p. 207, final numbered finding")]),
]
for url, expected, pages in editions:
    pdf = subprocess.check_output(["curl", "-fsSL", "--max-time", "90", url])
    actual = hashlib.sha256(pdf).hexdigest()
    if actual != expected:
        raise SystemExit(f"Edition has changed: {url} {actual}")
    for page, label in pages:
        print(f"{url}#page={page}  {label}")
