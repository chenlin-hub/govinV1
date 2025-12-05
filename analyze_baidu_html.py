import requests
from bs4 import BeautifulSoup, Comment
import json

def analyze_baidu_html():
    base_url = "https://www.baidu.com/s"
    keyword = "Python"
    
    headers = {
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
        "Connection": "keep-alive",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    params = {
        "rtt": "1",
        "bsst": "1",
        "cl": "2",
        "tn": "news",
        "rsv_dl": "ns_pc",
        "word": keyword,
        "pn": "0"
    }
    
    print("Fetching Baidu News page...")
    response = requests.get(base_url, headers=headers, params=params, verify=False)
    response.encoding = 'utf-8'
    
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Check for CAPTCHA or block
    if "安全验证" in response.text or "wappass.baidu.com" in response.text:
        print("WARNING: Baidu Security Verification triggered!")
    
    # Save HTML for manual inspection if needed
    with open('baidu_news_debug.html', 'w', encoding='utf-8') as f:
        f.write(response.text)
        
    print("HTML saved to baidu_news_debug.html")
    
    # Analyze items
    items = soup.find_all('div', class_='result-op')
    print(f"Found {len(items)} items with class 'result-op'")
    
    items_result = soup.find_all('div', class_='result')
    print(f"Found {len(items_result)} items with class 'result'")
    
    all_items = items + items_result
    
    for i, item in enumerate(all_items[:5]):
        print(f"\n--- Item {i} ---")
        # Check for comment
        comment = item.find(string=lambda text: isinstance(text, Comment) and text.strip().startswith("s-data:"))
        if comment:
            print("Found s-data comment")
            try:
                json_str = comment.strip()[7:]
                info = json.loads(json_str)
                print(f"Title from JSON: {info.get('title')}")
                print(f"Full JSON keys: {list(info.keys())}")
            except:
                print("Failed to parse JSON")
        else:
            print("No s-data comment found")
            
        # Check HTML structure
        h3 = item.find('h3')
        if h3:
            a = h3.find('a')
            if a:
                print(f"Title from HTML: {a.get_text(strip=True)}")
                print(f"URL: {a.get('href')}")
            else:
                print("h3 found but no a tag")
        else:
            print("No h3 tag found")
            print(f"First 200 chars of item: {item.prettify()[:200]}")

if __name__ == "__main__":
    analyze_baidu_html()
