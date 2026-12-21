#!/usr/bin/env python3
"""Fetch a public X post via FxEmbed; no API key, cookies or extra packages."""
import argparse
import datetime
import json
import re
import sys
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

def parse_url(value):
    u = urlsplit(value)
    if u.scheme != "https" or u.hostname not in {"x.com", "www.x.com", "twitter.com", "www.twitter.com", "mobile.twitter.com"}:
        raise ValueError("Use a public HTTPS X/Twitter status URL")
    m = re.fullmatch(r"/([A-Za-z0-9_]+)/status/(\d{1,22})(?:/[^?#]*)?", u.path)
    if not m:
        raise ValueError("Expected /handle/status/ID")
    return m.group(1), m.group(2)

def extract(payload, handle, post_id):
    tweet = payload.get("tweet")
    if not isinstance(tweet, dict) or str(tweet.get("id")) != post_id:
        return None
    author = tweet.get("author") or {}
    if str(author.get("screen_name", "")).lower() != handle.lower():
        return None
    body = tweet.get("text")
    if not isinstance(body, str) or not body.strip():
        return None
    # Article payloads are retained, not assumed to contain the complete text.
    return {"status": "partial" if tweet.get("article") or tweet.get("is_note_tweet") or tweet.get("truncated") or body.rstrip().endswith(("…", "...")) or re.search(r"https?://t\.co/", body) else "exact_post_text_article_completeness_unverified",
            "post_id": post_id, "author": author.get("screen_name"),
            "text": body, "article": tweet.get("article"), "url": tweet.get("url"),
            "raw_tweet": tweet}

def fetch(handle, post_id):
    attempts = []
    for endpoint in (f"https://api.fxtwitter.com/2/status/{post_id}",
                     f"https://api.fxtwitter.com/status/{post_id}"):
        try:
            req = Request(endpoint, headers={"User-Agent": "XResearchSkill/2.0 (public post retrieval)", "Accept": "application/json"})
            with urlopen(req, timeout=12) as response:
                payload = json.loads(response.read(4_000_001))
            result = extract(payload, handle, post_id)
            if result:
                result.update(source=endpoint, attempts=attempts)
                return result
            attempts.append({"source": endpoint, "error": "missing text or mismatched identity"})
        except HTTPError as e:
            attempts.append({"source": endpoint, "http_status": e.code})
            if e.code in (401, 403, 429):
                break
        except (URLError, TimeoutError, ValueError, TypeError) as e:
            attempts.append({"source": endpoint, "error": str(e)})
    return {"status": "unavailable", "post_id": post_id, "attempts": attempts}

def self_test():
    h, i = parse_url("https://x.com/Example/status/12345?s=46")
    assert (h, i) == ("Example", "12345")
    p = {"tweet": {"id": i, "author": {"screen_name": "example"}, "text": "hello"}}
    assert extract(p, h, i)["text"] == "hello"
    assert extract(p, "other", i) is None
    assert extract(p, h, "999") is None
    p["tweet"]["article"] = {"title": "preview"}
    assert extract(p, h, i)["status"] == "partial"
    try:
        parse_url("https://example.org/a/status/123")
    except ValueError:
        pass
    else:
        raise AssertionError("Non-X URL accepted")
    print("Offline fixture tests passed")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", nargs="?")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return
    if not args.url:
        parser.error("Provide a public X status URL")
    try:
        handle, post_id = parse_url(args.url)
    except ValueError as e:
        parser.error(str(e))
    result = fetch(handle, post_id)
    try:
        ts = ((int(post_id) >> 22) + 1288834974657) / 1000
        result["snowflake_utc_hint"] = datetime.datetime.fromtimestamp(ts, datetime.timezone.utc).isoformat()
    except (ValueError, OverflowError, OSError):
        pass
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(1 if result["status"] == "unavailable" else 0)

if __name__ == "__main__":
    main()
