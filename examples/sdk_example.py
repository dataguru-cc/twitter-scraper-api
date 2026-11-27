"""X (Twitter) scraper API: DataGuru Python SDK example.

Runs DataGuru's X (Twitter) APIs and prints the JSON they return:
  - X (Twitter) Profile: $0.0025 per successful request ($2.50 per 1,000)
  - X (Twitter) Search: $0.001 per successful request ($1.00 per 1,000)
  - X (Twitter) Trends: $0.003 per successful request ($3.00 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py x-profile
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def x_profile(dg):
    """X (Twitter) Profile: Get a public X (Twitter) profile: name, handle, bio, followers, following, verified status, and profile picture."""
    return dg.call(
        "x-profile",
        profile_url="https://x.com/NASA",
    )


def x_search(dg):
    """X (Twitter) Search: Search X (Twitter) posts and accounts by keyword or query."""
    return dg.call(
        "x-search",
        query="openai",
    )


def x_trends(dg):
    """X (Twitter) Trends: Get trending hashtags, topics, and discussions on X (Twitter) by country or worldwide."""
    return dg.call("x-trends")


EXAMPLES = {
    "x-profile": x_profile,
    "x-search": x_search,
    "x-trends": x_trends,
}
DEFAULT = ['x-profile', 'x-search', 'x-trends']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
