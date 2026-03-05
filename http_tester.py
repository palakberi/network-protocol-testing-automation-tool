import requests
import time

def test_http(host):
    url=f"http://{host}"

    try:
        start=time.time()
        response=requests.get(url, timeout=5)
        end=time.time()
        latency=round(end-start, 3)

        return response.status_code, latency

    except:
        return None, None