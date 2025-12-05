import requests
from bs4 import BeautifulSoup

url = "http://news.baidu.com/ns"
params = {
    "word": "四川",
    "tn": "news",
    "from": "news",
    "cl": "2",
    "rn": "20",
    "ct": "1"
}
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

try:
    response = requests.get(url, params=params, headers=headers, timeout=10)
    print(f"Status Code: {response.status_code}")
    print(f"Encoding: {response.encoding}")
    
    soup = BeautifulSoup(response.text, 'html.parser')
    # Print first 500 chars of prettified HTML to see structure
    print(soup.prettify()[:1000])
    
    # Check for result containers
    results = soup.find_all('div', class_='result')
    print(f"Found {len(results)} results with class 'result'")
    
    if results:
        first = results[0]
        print("First result snippet:")
        print(first.prettify()[:500])

except Exception as e:
    print(f"Error: {e}")
