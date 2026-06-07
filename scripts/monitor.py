import requests
import time

services = {
    "auth": "http://localhost:8001/health",
    "data": "http://localhost:8002/health",
    "gateway": "http://localhost:8000/health"
}

while True:
    print("\nChecking services...")

    for name, url in services.items():
        try:
            response = requests.get(url, timeout=5)

            if response.status_code == 200:
                print(f"OK: {name} is running")
            else:
                print(f"ALERT: {name} returned {response.status_code}")

        except Exception as e:
            print(f"ALERT: {name} unreachable")

    time.sleep(60)