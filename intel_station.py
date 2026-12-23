#!/usr/bin/env python3
"""Developer Resource Intel Station.

Uses the Exa Search API to discover free developer resources (credits,
free tiers, hackathon perks) and scores each source for credibility,
so the collection README can be updated with verified entries only.

Usage:
    EXA_API_KEY=... python3 intel_station.py "free API credits for developers"

Roadmap:
    - Scheduled sweeps across categories (search, inference, TTS, cloud)
    - Source accuracy evaluation: cross-check claims against official
      pricing pages, track hit rate per domain over time
    - Dedupe against existing README entries before proposing additions
"""
import json
import os
import sys
import urllib.request

EXA_ENDPOINT = "https://api.exa.ai/search"

# Domains whose claims are treated as primary sources.
OFFICIAL_HINTS = (".ai", ".io", ".com", ".dev", ".cloud")


def exa_search(query: str, num_results: int = 10) -> list[dict]:
    api_key = os.environ.get("EXA_API_KEY")
    if not api_key:
        raise SystemExit("Set EXA_API_KEY first")
    payload = json.dumps(
        {"query": query, "numResults": num_results, "contents": {"text": True}}
    ).encode()
    req = urllib.request.Request(
        EXA_ENDPOINT,
        data=payload,
        headers={"Content-Type": "application/json", "x-api-key": api_key},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp).get("results", [])


def credibility_score(url: str, text: str) -> float:
    """Heuristic source score in [0, 1]; refined by accuracy tracking."""
    score = 0.5
    if any(url.split("/")[2].endswith(h) for h in OFFICIAL_HINTS):
        score += 0.1
    for kw in ("pricing", "free tier", "credits", "no credit card"):
        if kw in text.lower():
            score += 0.1
    return min(score, 1.0)


def main() -> None:
    query = sys.argv[1] if len(sys.argv) > 1 else "free developer API credits"
    for r in exa_search(query):
        url = r.get("url", "")
        print(f"{credibility_score(url, r.get('text', '')):.2f}  {r.get('title')}  {url}")


if __name__ == "__main__":
    main()
