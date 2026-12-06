import json
import os
import tempfile
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path


FEED_URL = "https://letterboxd.com/idalen/rss/"
OUTPUT = Path("/etc/glance/assets/letterboxd/recent.json")
NAMESPACE = {"letterboxd": "https://letterboxd.com"}


class PosterParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.url = ""

    def handle_starttag(self, tag, attrs):
        if tag == "img" and not self.url:
            src = dict(attrs).get("src") or ""
            if src.startswith("https://"):
                self.url = src


def recent_films(feed):
    films = []
    for item in ET.fromstring(feed).findall("./channel/item"):
        title = item.findtext("letterboxd:filmTitle", namespaces=NAMESPACE)
        if not title:
            continue
        poster = PosterParser()
        poster.feed(item.findtext("description", ""))
        films.append({
            "title": title,
            "year": item.findtext("letterboxd:filmYear", "", NAMESPACE),
            "rating": item.findtext("letterboxd:memberRating", "", NAMESPACE),
            "link": item.findtext("link", ""),
            "poster": poster.url,
        })
        if len(films) == 3:
            break
    return films


def main():
    request = urllib.request.Request(FEED_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=20) as response:
        films = recent_films(response.read())

    # Keep the previous result available while writing the next one.
    with tempfile.NamedTemporaryFile(mode="w", dir=OUTPUT.parent, delete=False) as output:
        temporary = Path(output.name)
        try:
            json.dump({"films": films}, output)
            output.close()
            temporary.chmod(0o644)
            os.replace(temporary, OUTPUT)
        finally:
            temporary.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
