#!/usr/bin/env python3
"""
微信读书/知乎/豆瓣 内容抓取工具
定价：¥500 - ¥3,000
"""

import argparse
import json
import time
from pathlib import Path
from datetime import datetime

try:
    import requests
    from bs4 import BeautifulSoup
    HAS_DEPS = True
except ImportError:
    HAS_DEPS = False


class ContentScraper:
    def __init__(self, output_dir="scraped-data"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def scrape_zhihu(self, topic: str, limit: int = 10) -> list:
        """抓取知乎话题"""
        results = []
        print(f"🔍 抓取知乎话题: {topic}")
        # 示例代码，实际需要完整实现
        return results

    def scrape_douban_books(self, category: str = "fiction", limit: int = 20) -> list:
        """抓取豆瓣图书"""
        results = []
        url = f"https://book.douban.com/tag/{category}"
        headers = {"User-Agent": "Mozilla/5.0"}

        resp = requests.get(url, headers=headers, timeout=15)
        soup = BeautifulSoup(resp.text, 'html.parser')

        for book in soup.select(".subject-item")[:limit]:
            title_el = book.select_one(".info h2 a")
            author_el = book.select_one(".pub")
            rating_el = book.select_one(".rating_nums")

            if title_el:
                results.append({
                    "title": title_el.text.strip(),
                    "link": title_el.get("href"),
                    "author": author_el.text.strip() if author_el else "",
                    "rating": rating_el.text.strip() if rating_el else "0.0"
                })

        return results

    def save_results(self, results: list, name: str):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = self.output_dir / f"{name}_{timestamp}.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
        print(f"✅ 已保存 {len(results)} 条到 {output_file}")
        return output_file


def main():
    if not HAS_DEPS:
        print("请先安装: pip install requests beautifulsoup4")
        return

    parser = argparse.ArgumentParser(description="内容抓取工具")
    parser.add_argument("--douban", choices=["fiction", "non-fiction", "tech", "business"])
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--output", default="scraped-data")
    args = parser.parse_args()

    scraper = ContentScraper(output_dir=args.output)

    if args.douban:
        results = scraper.scrape_douban_books(args.douban, args.limit)
        scraper.save_results(results, f"douban_{args.douban}")
        for r in results[:5]:
            print(f"  📚 {r['title']} ({r['rating']})")


if __name__ == "__main__":
    main()
