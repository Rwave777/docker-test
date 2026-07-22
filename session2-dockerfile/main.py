import requests

response = requests.get("https://httpbin.org/get")
print(f"ステータスコード: {response.status_code}")
print("通信成功！")