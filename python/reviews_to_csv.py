"""Export App Store reviews of one app from several countries to one CSV file.

    export RAPIDAPI_KEY=...
    python reviews_to_csv.py 324684580 us,gb,de        # Spotify, three countries -> reviews.csv
    python reviews_to_csv.py com.spotify.client jp 1,2 # only 1 and 2 star reviews

The app can be an App Store link, the numeric ID or the bundle ID.
"""
import csv
import os
import sys

import requests

HOST = "app-store-scraper-apps-reviews-charts.p.rapidapi.com"
HEADERS = {"x-rapidapi-host": HOST, "x-rapidapi-key": os.environ["RAPIDAPI_KEY"]}
COLUMNS = ["country", "reviewDate", "reviewRating", "reviewVersion", "reviewTitle", "reviewText"]


def main(app, countries="us", stars=""):
    rows = []
    for c in countries.split(","):
        q = {"id": app, "country": c, "limit": 100}
        if stars:
            q["stars"] = stars
        r = requests.get(f"https://{HOST}/reviews", headers=HEADERS, params=q, timeout=120)
        if r.status_code != 200:
            print(f"{c}: HTTP {r.status_code} {r.text[:200]}")
            continue
        got = r.json()["reviews"]
        rows += got
        print(f"{c}: {len(got)} reviews")
    with open("reviews.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, COLUMNS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} rows written to reviews.csv")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(*sys.argv[1:4])
