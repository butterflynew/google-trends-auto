from pytrends.request import TrendReq
import json

pytrends = TrendReq(hl='en-IN', tz=330)

# THIS works on GitHub Actions (trending_searches does NOT)
trends = pytrends.today_searches(pn='IN')

keywords = [
    "startup","business","company","market",
    "stock","finance","economy","investment",
    "crypto","ai","bank","funding"
]

result = []
for t in trends:
    if any(k in t.lower() for k in keywords):
        result.append({
            "topic": t,
            "source": "google_trends"
        })

with open("trends.json", "w") as f:
    json.dump(result, f, indent=2)
