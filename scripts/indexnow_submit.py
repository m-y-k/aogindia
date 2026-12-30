"""Submit all URLs from sitemap.xml to IndexNow (Bing / Yandex / Search Engines)."""
import json
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

HOST = "aogindia.com"
KEY = "89ca74964d6f4c24a1c034e6603caf58"
KEY_LOCATION = f"https://{HOST}/{KEY}.txt"
ENDPOINT = "https://api.indexnow.org/indexnow"


def load_sitemap_urls(sitemap_path: Path) -> list[str]:
    tree = ET.parse(sitemap_path)
    root = tree.getroot()
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    return [loc.text.strip() for loc in root.findall(".//sm:loc", ns) if loc.text]


def submit_indexnow(urls: list[str]) -> None:
    payload = {
        "host": HOST,
        "key": KEY,
        "keyLocation": KEY_LOCATION,
        "urlList": urls,
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT,
        data=data,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        print(f"IndexNow HTTP {resp.status}: submitted {len(urls)} URLs")


if __name__ == "__main__":
    root_dir = Path(__file__).resolve().parent.parent
    urls = load_sitemap_urls(root_dir / "sitemap.xml")
    if not urls:
        raise SystemExit("No URLs found in sitemap.xml")
    submit_indexnow(urls)
