from pytrends.request import TrendReq
import json
import time

# Proper pytrends init for GitHub Actions
pytrends = TrendReq(
    hl="en-IN",
    tz=330,
    retries=3,
    backoff_factor=0.4,
    timeout=(10, 25)
)

keywords = [
    "startup", "business", "company", "market",
    "stock", "finance", "economy", "investment",
    "crypto", "ai", "bank", "funding"
]

result = []

try:
    # TODAY trending searches (NOT random)
    trends = pytrends.today_searches(pn="IN")

    for t in trends:
        if any(k in t.lower() for k in keywords):
            result.append({
                "topic": t,
                "source": "google_trends"
            })

except Exception as e:
    # FAIL-SAFE: do NOT break workflow
    result.append({
        "topic": "fallback_no_trends_today",
        "source": "google_trends_error"
    })

with open("trends.json", "w") as f:
    json.dump(result, f, indent=2)
