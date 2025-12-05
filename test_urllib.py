import urllib.request
import urllib.error

print("Testing urllib request to baidu.com")
try:
    import urllib.parse
    query = urllib.parse.quote("四川")
    req = urllib.request.Request(
        f"https://www.baidu.com/s?wd={query}", 
        headers={'User-Agent': 'Mozilla/5.0'}
    )
    with urllib.request.urlopen(req, timeout=10) as response:
        print(f"Status: {response.status}")
        print(f"Content length: {len(response.read())}")
except Exception as e:
    print(f"Error: {e}")
