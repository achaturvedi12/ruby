import requests
import time
import os

r2_url = os.getenv("R2_URL", "http://r2")

def call_r2():
    try:
        response = requests.get(r2_url)
        print(f"[r1] Called r2: {response.text}")
    except Exception as e:
        print(f"[r1] Error calling r2: {e}")

if __name__ == "__main__":
    while True:
        call_r2()
        time.sleep(30)
