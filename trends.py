from pytrends.request import TrendReq
import json

pytrends = TrendReq(hl='en-IN', tz=330)
trends = pytrends.trending_searches(pn='india')

keywords = [
    "startup","business","company","market",
    "stock","finance","economy","investment",
    "crypto","ai","bank","funding"
]

result = []
for t in trends[0].tolist():
    if any(k in t.lower() for k in keywords):
        result.append({
            "topic": t,
            "source": "google_trends"
        })

with open("trends.json", "w") as f:
    json.dump(result, f, indent=2)
