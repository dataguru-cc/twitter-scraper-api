# X (Twitter) Scraper API

Scrape X (Twitter) with a JSON API. This repo has working Python examples for DataGuru's X (Twitter) scraper APIs: X (Twitter) Profile, X (Twitter) Search and X (Twitter) Trends.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0028 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## X (Twitter) APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [X (Twitter) Profile](#x-twitter-profile) | Get a public X (Twitter) profile: name, handle, bio, followers, following, verified status, and profile picture. | $0.0031 | [https://dataguru.cc/apis/x-profile/](https://dataguru.cc/apis/x-profile/) |
| [X (Twitter) Search](#x-twitter-search) | Search X (Twitter) posts and accounts by keyword or query. | $0.0028 | [https://dataguru.cc/apis/x-search/](https://dataguru.cc/apis/x-search/) |
| [X (Twitter) Trends](#x-twitter-trends) | Get trending hashtags, topics, and discussions on X (Twitter) by country or worldwide. | $0.0165 | [https://dataguru.cc/apis/x-trends/](https://dataguru.cc/apis/x-trends/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/twitter-scraper-api.git
cd twitter-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py x-profile
```

## Examples

Every example covers all 3 X (Twitter) APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O x-twitter.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### X (Twitter) Profile

Get a public X (Twitter) profile: name, handle, bio, followers, following, verified status, and profile picture.

- Endpoint: `POST https://api.dataguru.cc/api/v1/x/profile`
- Price: $0.0031 per successful request ($3.10 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/x-profile/
- Documentation: https://dataguru.cc/documentation/x-profile/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `profile_url` | string | yes | Public X profile URL or username, e.g. https://x.com/elonmusk |

**Response fields:** `username`, `full_name`, `biography`, `external_link`, `follower_count`, `following_count`, `total_post_count`, `account_category`, `verified_badge`, `profile_picture_hd_url`, `unique_id`, `nickname`, `total_heart_like_count`, `video_count`, `screen_name`, `location`, `join_date`, `verified_type`, `pinned_tweet_id`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/x/profile" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"profile_url": "https://x.com/NASA"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "user_profile": {
    "username": "MrBeast",
    "full_name": "MrBeast",
    "biography": "I want to make the world a better place",
    "external_link": "",
    "follower_count": 35061271,
    "following_count": 2320,
    "total_post_count": 8095,
    "account_category": "Beast Industries",
    "verified_badge": true,
    "profile_picture_hd_url": "https://pbs.twimg.com/profile_images/2109534182598733824/lxdYUUP5_400x400.jpg",
    "unique_id": "2455740283",
    "nickname": "MrBeast",
    "total_heart_like_count": null,
    "video_count": null,
    "screen_name": "MrBeast",
    "location": "Follow me for a cookie",
    "join_date": "2014-04-21",
    "verified_type": "Blue",
    "pinned_tweet_id": ""
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "X (Twitter) Profile",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### X (Twitter) Search

Search X (Twitter) posts and accounts by keyword or query.

- Endpoint: `POST https://api.dataguru.cc/api/v1/x/search`
- Price: $0.0028 per request ($2.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/x-search/
- Documentation: https://dataguru.cc/documentation/x-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of search results to return (1-50). Default: `5`. |
| `query` | string | yes | Search query or topic, e.g. "openai" or "AI". |

**Response fields:** `query`, `search_url`, `total_results`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/x/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "openai"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "x_search": {
    "query": "openai",
    "search_url": "https://x.com/search?q=openai",
    "total_results": 5,
    "results": [
      {
        "post_id": "2132557293476823050",
        "post_url": "https://x.com/OpenAI/status/2132557293476823050",
        "author_username": "OpenAI",
        "author_name": "OpenAI",
        "author_id": "",
        "author_profile_image": "",
        "text": "Pinned OpenAI @OpenAI 17h You speak. Skydive does.\n\nIntroducing Skydive in ChatGPT: a whole new way of using your computer. Just tell it what you want, by speaking or typing, and watch it happen at lightning speed.\n\nRolling out today in the ChatGPT desktop app for macOS to Pro users outside the EEA, UK, and Switzerland, and Business Premium users everywhere. 00:00 4.4K 22K 104K 25M",
        "embedded_hashtags": [],
        "create_time": "2026-12-14T20:12:47Z",
        "reply_count": 4400,
        "retweet_count": 22000,
        "like_count": 104000,
        "quote_count": null,
        "view_count": 25000000,
        "save_count": null,
        "is_retweet": false,
        "is_pinned": false
      },
      {
        "post_id": "2132612939320553826",
        "post_url": "https://x.com/OpenAI/status/2132612939320553826",
        "author_username": "OpenAI",
        "author_name": "OpenAI",
        "author_id": "",
        "author_profile_image": "",
        "text": "OpenAI @OpenAI 14h Preserving human understanding is essential to keeping people in control of technology. It’s also a goal in its own right.\n\nWe’re sharing our current thinking on the limits human understanding should place on AI capabilities. This includes the steps we’re taking to make models’ Show more Preserving human understanding in the age of superintelligence From openai.com 396 795 4.7K…",
        "embedded_hashtags": [],
        "create_time": "2026-12-14T23:12:47Z",
        "reply_count": 396,
        "retweet_count": 795,
        "like_count": 4700,
        "quote_count": null,
        "view_count": 839000,
        "save_count": null,
        "is_retweet": false,
        "is_pinned": false
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "X (Twitter) Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### X (Twitter) Trends

Get trending hashtags, topics, and discussions on X (Twitter) by country or worldwide.

- Endpoint: `POST https://api.dataguru.cc/api/v1/x/trends`
- Price: $0.0165 per successful request ($16.50 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/x-trends/
- Documentation: https://dataguru.cc/documentation/x-trends/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `include_tweets` | boolean | no | Whether to include sample tweets for the top trends. Default: `False`. |
| `limit` | integer | no | Maximum number of trending items to return (1-100). Default: `50`. |
| `location` | string | no | Country name, country code, or "worldwide" (e.g. us, uk, worldwide). Default: `worldwide`. |
| `tweets_limit` | integer | no | Number of sample tweets per trend if include_tweets is true (1-10). Default: `3`. |

**Response fields:** `location`, `location_slug`, `source_url`, `scraped_at`, `total_trends`, `total_hashtags`, `total_topics`, `top_hashtags`, `popular_topics`, `all_trends`, `longest_trending`, `new_trends`, `hourly_timeline`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/x/trends" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "x_trends": {
    "location": "Worldwide",
    "location_slug": "worldwide",
    "source_url": "https://trends24.in/",
    "scraped_at": "2026-12-15T13:28:10Z",
    "total_trends": 50,
    "total_hashtags": 5,
    "total_topics": 45,
    "top_hashtags": [
      {
        "rank": 2,
        "name": "#虹ヶ咲",
        "type": "hashtag",
        "clean_name": "虹ヶ咲",
        "description": "yoman21a (@yoman21a_SSB) on X - Howl.Link",
        "post_url": "https://x.com/search?q=%23%E8%99%B9%E3%83%B6%E5%92%B2",
        "current_rank": 2,
        "peak_rank": 2,
        "hours_trending": 1,
        "rank_change": "NEW",
        "status": "NEW",
        "tweet_count": "10823",
        "hashtag": "#虹ヶ咲",
        "overall_rank": 2
      },
      {
        "rank": 3,
        "name": "#ViVi国宝級イケメンランキング",
        "type": "hashtag",
        "clean_name": "ViVi国宝級イケメンランキング",
        "description": "ViVi国宝級イケメンランキング2026年下半期＜全順位＞を発表！NOW部門では山中柔太朗が殿堂入り！NEXT部門、ADULT部門の１位は？ - ViVi",
        "post_url": "https://x.com/search?q=%23ViVi%E5%9B%BD%E5%AE%9D%E7%B4%9A%E3%82%A4%E3%82%B1%E3%83%A1%E3%83%B3%E3%83%A9%E3%83%B3%E3%82%AD%E3%83%B3%E3%82%B0",
        "current_rank": 4,
        "peak_rank": 1,
        "hours_trending": 5,
        "rank_change": "NEW",
        "status": "NEW",
        "tweet_count": "48465",
        "hashtag": "#ViVi国宝級イケメンランキング",
        "overall_rank": 4
      }
    ],
    "popular_topics": [
      {
        "rank": 1,
        "name": "GRABFOOD AND WILLIAMEST",
        "type": "topic",
        "clean_name": "GRABFOOD AND WILLIAMEST",
        "description": "House of Lowlights (@HouseLowlights) on X - Howl.Link",
        "post_url": "https://x.com/search?q=GRABFOOD%20AND%20WILLIAMEST",
        "current_rank": 3,
        "peak_rank": 1,
        "hours_trending": 3,
        "rank_change": "-2",
        "status": "FALLING",
        "tweet_count": null,
        "topic": "GRABFOOD AND WILLIAMEST",
        "overall_rank": 3
      },
      {
        "rank": 5,
        "name": "LENAMIU BLACK MAGIC SPELLBOUND",
        "type": "topic",
        "clean_name": "LENAMIU BLACK MAGIC SPELLBOUND",
        "description": "",
        "post_url": "https://x.com/search?q=LENAMIU%20BLACK%20MAGIC%20SPELLBOUND",
        "current_rank": 10,
        "peak_rank": 7,
        "hours_trending": 3,
        "rank_change": "-3",
        "status": "FALLING",
        "tweet_count": "36356",
        "topic": "LENAMIU BLACK MAGIC SPELLBOUND",
        "overall_rank": 10
      }
    ],
    "all_trends": [
      {
        "rank": 2,
        "name": "#虹ヶ咲",
        "type": "hashtag",
        "clean_name": "虹ヶ咲",
        "description": "yoman21a (@yoman21a_SSB) on X - Howl.Link",
        "post_url": "https://x.com/search?q=%23%E8%99%B9%E3%83%B6%E5%92%B2",
        "current_rank": 2,
        "peak_rank": 2,
        "hours_trending": 1,
        "rank_change": "NEW",
        "status": "NEW",
        "tweet_count": "10823"
      },
      {
        "rank": 4,
        "name": "#ViVi国宝級イケメンランキング",
        "type": "hashtag",
        "clean_name": "ViVi国宝級イケメンランキング",
        "description": "ViVi国宝級イケメンランキング2026年下半期＜全順位＞を発表！NOW部門では山中柔太朗が殿堂入り！NEXT部門、ADULT部門の１位は？ - ViVi",
        "post_url": "https://x.com/search?q=%23ViVi%E5%9B%BD%E5%AE%9D%E7%B4%9A%E3%82%A4%E3%82%B1%E3%83%A1%E3%83%B3%E3%83%A9%E3%83%B3%E3%82%AD%E3%83%B3%E3%82%B0",
        "current_rank": 4,
        "peak_rank": 1,
        "hours_trending": 5,
        "rank_change": "NEW",
        "status": "NEW",
        "tweet_count": "48465"
      }
    ],
    "longest_trending": [
      {
        "rank": 19,
        "name": "Pastor Bolaji",
        "type": "topic",
        "clean_name": "Pastor Bolaji",
        "description": "",
        "post_url": "https://x.com/search?q=Pastor%20Bolaji",
        "current_rank": 19,
        "peak_rank": 7,
        "hours_trending": 17,
        "rank_change": "-8",
        "status": "FALLING",
        "tweet_count": "120663"
      },
      {
        "rank": 4,
        "name": "#ViVi国宝級イケメンランキング",
        "type": "hashtag",
        "clean_name": "ViVi国宝級イケメンランキング",
        "description": "ViVi国宝級イケメンランキング2026年下半期＜全順位＞を発表！NOW部門では山中柔太朗が殿堂入り！NEXT部門、ADULT部門の１位は？ - ViVi",
        "post_url": "https://x.com/search?q=%23ViVi%E5%9B%BD%E5%AE%9D%E7%B4%9A%E3%82%A4%E3%82%B1%E3%83%A1%E3%83%B3%E3%83%A9%E3%83%B3%E3%82%AD%E3%83%B3%E3%82%B0",
        "current_rank": 4,
        "peak_rank": 1,
        "hours_trending": 5,
        "rank_change": "NEW",
        "status": "NEW",
        "tweet_count": "48465"
      }
    ],
    "new_trends": [
      {
        "name": "#YesSirJASPERmv",
        "rank": 1,
        "type": "hashtag",
        "post_url": "https://x.com/search?q=%23YesSirJASPERmv"
      },
      {
        "name": "#虹ヶ咲",
        "rank": 2,
        "type": "hashtag",
        "post_url": "https://x.com/search?q=%23%E8%99%B9%E3%83%B6%E5%92%B2"
      }
    ],
    "hourly_timeline": [
      {
        "time": "Tue Dec 15 2026 12:42:25 GMT+0000 (Coordinated Universal Time)",
        "top_trends": [
          "#YesSirJASPERmv",
          "#虹ヶ咲",
          "GRABFOOD AND WILLIAMEST",
          "#ViVi国宝級イケメンランキング",
          "#ホロライブ0期生"
        ]
      },
      {
        "time": "Tue Dec 15 2026 11:52:24 GMT+0000 (Coordinated Universal Time)",
        "top_trends": [
          "GRABFOOD AND WILLIAMEST",
          "#バナナサンド",
          "#ネット流行語100",
          "#仰天ニュース",
          "#PixVerseV7"
        ]
      }
    ]
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "X (Twitter) Trends",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
