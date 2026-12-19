"""Retrieve published employer feeds. No candidate data, authentication or submissions."""
import argparse
from datetime import datetime, timezone
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.request import urlopen

URLS = {
    "greenhouse":"https://boards-api.greenhouse.io/v1/boards/{}/jobs?content=true",
    "lever":"https://api.lever.co/v0/postings/{}?mode=json",
    "lever-eu":"https://api.eu.lever.co/v0/postings/{}?mode=json",
    "ashby":"https://api.ashbyhq.com/posting-api/job-board/{}?includeCompensation=true"
}

class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.data = []
    def handle_data(self, data):
        self.data.append(data)

def clean(content):
    parser = Text()
    parser.feed(html.unescape(content or ""))
    parser.close()
    return " ".join(" ".join(parser.data).split())

def normalize(provider, board, data):
    rows = data if provider.startswith("lever") else data["jobs"]
    if not isinstance(rows, list):
        raise ValueError("Unexpected job feed")
    for item in rows:
        if item.get("isListed") is False:
            continue
        if provider=="greenhouse":
            title, url = item["title"], item["absolute_url"]
            location = (item.get("location") or {}).get("name")
            description = clean(item.get("content"))
        elif provider=="ashby":
            title, url = item["title"], item["jobUrl"]
            location = item.get("location")
            description = item.get("descriptionPlain") or clean(item.get("descriptionHtml"))
        else:
            title, url = item["text"], item["hostedUrl"]
            location = (item.get("categories") or {}).get("location")
            chunks = [item.get("descriptionPlain") or clean(item.get("description"))]
            for block in item.get("lists") or []:
                chunks.extend([block.get("text"), clean(block.get("content"))])
            chunks.append(item.get("additionalPlain") or clean(item.get("additional")))
            description = "\n".join(filter(None,chunks))
        if not title or not url or not url.startswith("https://"):
            raise ValueError("Invalid posting title or URL")
        yield dict(provider=provider,board=board,title=title,location=location,
                   posting_id=item.get("id"),requisition_id=item.get("requisition_id"),
                   url=url,apply_url=item.get("applyUrl"),description=description,
                   published_at=item.get("publishedAt") or item.get("first_published"),
                   updated_at=item.get("updated_at"),workplace=item.get("workplaceType"),
                   compensation=item.get("compensation") or item.get("salaryRange"),
                   secondary_locations=item.get("secondaryLocations"))

def fetch(source):
    provider, sep, board = source.partition(":")
    if provider not in URLS or not sep or not re.fullmatch(r"[A-Za-z0-9_-]+",board):
        raise ValueError("Use provider:board with a verified public board slug")
    with urlopen(URLS[provider].format(board),timeout=20) as response:
        data = json.load(response)
    return list(normalize(provider,board,data))

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("sources",nargs="+",help="greenhouse:slug, lever:slug, lever-eu:slug or ashby:slug")
    p.add_argument("--out",type=Path,required=True,help="New JSON snapshot path")
    p.add_argument("--title",action="append",default=[],help="Optional case-insensitive substring. Repeat to match any.")
    args = p.parse_args()
    jobs, failures, counts = {}, {}, {}
    for source in dict.fromkeys(args.sources):
        try:
            rows = fetch(source)
            counts[source] = len(rows)
            for row in rows:
                if not args.title or any(q.casefold() in row["title"].casefold() for q in args.title):
                    key = (source,row["posting_id"] or row["url"])
                    jobs[key]=row
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
            failures[source]=str(exc)
    snapshot=dict(observed_at=datetime.now(timezone.utc).isoformat(), counts=counts,
                  failures=failures, jobs=list(jobs.values()))
    with args.out.open("x", encoding="utf-8") as f:
        json.dump(snapshot, f, ensure_ascii=False, indent=2)
    print(json.dumps(dict(feed_counts=counts, matches=len(jobs),failures=failures)))
    raise SystemExit(0 if not failures else 1)
