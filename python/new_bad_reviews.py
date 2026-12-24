"""Print only the 1 and 2 star reviews that are new since the last run. Run it once a day from cron.

    export RAPIDAPI_KEY=...
    python new_bad_reviews.py 324684580 us
"""
import json
import os
import sys
from pathlib import Path

import requests

HOST = "app-store-scraper-apps-reviews-charts.p.rapidapi.com"
HEADERS = {"x-rapidapi-host": HOST, "x-rapidapi-key": os.environ["RAPIDAPI_KEY"]}


def main(app, country="us"):
    state = Path(f"seen-{country}.json")
    seen = set(json.loads(state.read_text())) if state.exists() else set()
    r = requests.get(f"https://{HOST}/reviews", headers=HEADERS, timeout=120,
                     params={"id": app, "country": country, "stars": "1,2", "limit": 100})
    r.raise_for_status()
    reviews = r.json()["reviews"]
    new = [x for x in reviews if x["reviewId"] not in seen]
    for x in new:
        print(f"[{x['reviewRating']}] {x['reviewDate'][:10]} v{x['reviewVersion']}  {x['reviewTitle']}\n    {x['reviewText'][:300]}")
    state.write_text(json.dumps(sorted(seen | {x["reviewId"] for x in reviews})))
    print(f"{len(new)} new low reviews")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(*sys.argv[1:3])
