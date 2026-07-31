#!/usr/bin/env python3
"""Fetch the top 10 Hacker News stories and print them as a markdown table.

Uses only the Python standard library (urllib + json).
"""

import json
import urllib.request

API = "https://hacker-news.firebaseio.com/v0"


def fetch_json(url: str):
    """Fetch a URL and parse the JSON response."""
    with urllib.request.urlopen(url, timeout=30) as resp:
        return json.load(resp)


def main() -> None:
    top_ids = fetch_json(f"{API}/topstories.json")[:10]

    print("| Rank | Title | Points | Comments | URL |")
    print("| ---: | :---- | -----: | -------: | :-- |")

    for rank, item_id in enumerate(top_ids, start=1):
        item = fetch_json(f"{API}/item/{item_id}.json")
        title = item.get("title", "(deleted)").replace("|", "\\|")
        points = item.get("score", 0)
        comments = item.get("descendants", 0)
        url = item.get("url") or f"https://news.ycombinator.com/item?id={item_id}"
        print(f"| {rank} | {title} | {points} | {comments} | {url} |")


if __name__ == "__main__":
    main()
