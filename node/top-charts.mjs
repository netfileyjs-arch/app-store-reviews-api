// Print the App Store top chart of a country. Node.js 18 or newer, no packages.
//   RAPIDAPI_KEY=... node top-charts.mjs gb topFree
const HOST = "app-store-scraper-apps-reviews-charts.p.rapidapi.com";
const [country = "us", chart = "topFree"] = process.argv.slice(2);

const r = await fetch(`https://${HOST}/top-charts?${new URLSearchParams({ chart, country })}`, {
  headers: { "x-rapidapi-host": HOST, "x-rapidapi-key": process.env.RAPIDAPI_KEY },
});
if (!r.ok) throw new Error(`HTTP ${r.status} ${await r.text()}`);
const { apps } = await r.json();
for (const a of apps.slice(0, 20)) console.log(String(a.rank).padStart(3), a.title);
