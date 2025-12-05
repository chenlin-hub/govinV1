import requests
import time

url = "https://www.baidu.com/s"
params = {
    "rtt": "1",
    "bsst": "1",
    "cl": "2",
    "tn": "news",
    "rsv_dl": "ns_pc",
    "word": "四川",
    "pn": "0"
}
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

print("Test 5: Curl User-Agent")
try:
    headers = {"User-Agent": "curl/7.83.1"}
    r = requests.get("https://www.baidu.com", headers=headers, timeout=5)
    print(f"Status: {r.status_code}")
except Exception as e:
    print(f"Error: {e}")

print("\nTest 4: HTTP URL")
try:
    r = requests.get("http://www.baidu.com", timeout=5)
    print(f"Status: {r.status_code}")
except Exception as e:
    print(f"Error: {e}")


print("\nTest 2: Search GET with params")
try:
    r = requests.get(url, params=params, headers=headers, verify=False, timeout=10)
    print(f"Status: {r.status_code}")
    if "安全验证" in r.text:
        print("Security Check detected")
    else:
        print("Content length:", len(r.text))
except Exception as e:
    print(f"Error: {e}")

print("\nTest 3: Search GET with Session")
try:
    s = requests.Session()
    r = s.get(url, params=params, headers=headers, verify=False, timeout=10)
    print(f"Status: {r.status_code}")
except Exception as e:
    print(f"Error: {e}")
