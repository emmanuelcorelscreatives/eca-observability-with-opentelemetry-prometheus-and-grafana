import os
import json
import urllib.request

with urllib.request.urlopen(f"http://127.0.0.1:{int(os.getenv('LAB_AVAILABILITY_PORT', '8080'))}/availability?sku=demo-item", timeout=5) as response:
    print(json.dumps(json.load(response)))
