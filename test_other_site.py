import requests

print("Testing bing.com")
try:
    r = requests.get("https://www.bing.com", timeout=5)
    print(f"Bing Status: {r.status_code}")
except Exception as e:
    print(f"Bing Error: {e}")
    
print("\nTesting baidu.com")
try:
    r = requests.get("https://www.baidu.com", timeout=5)
    print(f"Baidu Status: {r.status_code}")
except Exception as e:
    print(f"Baidu Error: {e}")
