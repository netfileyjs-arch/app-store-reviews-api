# App Store Reviews API - export reviews, ratings and top charts (Python, Node.js, cURL, n8n)

App Store reviews, app details, keyword search and top charts of any country as JSON, without an Apple login. The examples export reviews of several countries to CSV and print only the bad reviews that are new since yesterday.

API: [App Store Scraper - Apps, Reviews, Charts](https://rapidapi.com/sugared-ship-tools-api/api/app-store-scraper-apps-reviews-charts) on RapidAPI. The free plan has 1,000 requests a month and stops at the limit.

## Quick start

1. Get a key: open the [pricing page](https://rapidapi.com/sugared-ship-tools-api/api/app-store-scraper-apps-reviews-charts/pricing), pick **BASIC** (free) and copy your key from the playground.
2. Run an example:

```bash
git clone https://github.com/netfileyjs-arch/app-store-reviews-api
cd app-store-reviews-api
pip install requests        # only for the Python examples
export RAPIDAPI_KEY=your-key
```

```text
$ python python/reviews_to_csv.py 324684580 us,gb
us: 100 reviews
gb: 100 reviews
200 rows written to reviews.csv
```

## Examples

| File | What it does | Run |
|---|---|---|
| [`python/reviews_to_csv.py`](python/reviews_to_csv.py) | Reviews of several countries to one CSV | `python python/reviews_to_csv.py 324684580 us,gb` |
| [`python/new_bad_reviews.py`](python/new_bad_reviews.py) | Only new 1 and 2 star reviews, for a daily cron job | `python python/new_bad_reviews.py 324684580 us` |
| [`node/top-charts.mjs`](node/top-charts.mjs) | Top free, paid or grossing apps of a country | `node node/top-charts.mjs gb topFree` |

### cURL

```bash
curl "https://app-store-scraper-apps-reviews-charts.p.rapidapi.com/reviews?id=324684580&country=us&stars=1&limit=20" \
  -H "x-rapidapi-host: app-store-scraper-apps-reviews-charts.p.rapidapi.com" \
  -H "x-rapidapi-key: YOUR_RAPIDAPI_KEY"
```

Answer (shortened):

```json
{
  "app": {
    "title": "Spotify: Music and Podcasts",
    "rating": 4.76649,
    "ratingCount": 43843452,
    "country": "us"
  },
  "count": 20,
  "reviews": [
    {
      "country": "us",
      "title": "Spotify: Music and Podcasts",
      "reviewRating": 1,
      "reviewTitle": "No me deja pagar premium",
      "reviewText": "????",
      "reviewVersion": "9.2.10",
      "reviewDate": "2026-12-22T23:05:05-07:00"
    }
  ]
}
```

## No code: n8n, Make, Zapier

**n8n:** import [`n8n/app-store-reviews-api.json`](n8n/app-store-reviews-api.json) (menu > *Import from File*) and put your key in the HTTP Request node. Runs every morning at 8 and gives one item per 1 or 2 star review of the last day. Connect Slack, Telegram or Google Sheets after it.

In Make add **HTTP > Make a request**, in Zapier **Webhooks by Zapier > Custom Request**:

| Field | Value |
|---|---|
| URL | `https://app-store-scraper-apps-reviews-charts.p.rapidapi.com/reviews` |
| Method | GET |
| Header `x-rapidapi-host` | `app-store-scraper-apps-reviews-charts.p.rapidapi.com` |
| Header `x-rapidapi-key` | your key |
| Query string | `id` = `324684580`, `country` = `us`, `stars` = `1`, `limit` = `20` |

## Good to know

- Apple publishes at most 500 recent reviews per country and sort order, so older reviews are not available.
- Apple's review feed is sometimes empty for an app. The API then reads the reviews on the public app page, about 10, and says so in `reviewSource`.
- It is not App Store Connect: no sales, downloads or replies to reviews. Google Play is not covered.

## When you do not need this API

For your own apps, Apple's [App Store Connect API](https://developer.apple.com/documentation/appstoreconnectapi) returns every review and lets you reply. This API is for apps you do not own: competitors, market research, watching a category.

## Price

| Plan | Price / month | Requests / month |
|---|---|---|
| BASIC | Free | 1,000 |
| PRO | $4.99 | 25,000 |
| ULTRA | $29.99 | 50,000 |
| MEGA | $79.99 | 200,000 |

Prices are those of the [RapidAPI page](https://rapidapi.com/sugared-ship-tools-api/api/app-store-scraper-apps-reviews-charts/pricing), which is always the current one.

## More tools

Same maker, same style: [Website to Markdown API](https://github.com/netfileyjs-arch/website-to-markdown-api), [PDF Merge and Split API](https://github.com/netfileyjs-arch/pdf-merge-split-api), [PDF Compress API](https://github.com/netfileyjs-arch/pdf-compress-api), [Disposable Email Check API](https://github.com/netfileyjs-arch/disposable-email-check-api). All of them: [sugared-ship-tools](https://github.com/netfileyjs-arch/sugared-ship-tools).

Found a bug or need another example? Open an issue.

The code in this repository is MIT licensed. It is maintained by Sugared Ship Tools, the maker of the API.
