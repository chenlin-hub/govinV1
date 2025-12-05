from app.crawler.baidu_news_spider import scrape_baidu_news
import json
import sys

keyword = "四川"
if len(sys.argv) > 1:
    keyword = sys.argv[1]

print(f"Starting Baidu News Spider Test with keyword: {keyword}")
try:
    results = scrape_baidu_news(keyword, max_results=5)
    print(f"Found {len(results)} results.")
    print(json.dumps(results, indent=2, ensure_ascii=False))
except Exception as e:
    print(f"Error: {e}")
