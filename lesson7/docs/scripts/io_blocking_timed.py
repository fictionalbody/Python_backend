from datetime import datetime

import requests

# long wait time URLs
urls = [
    "https://www.healthunit.com/",
    "https://www.nytimes.com/interactive/2023/us/2023-year-in-graphics.html"
] * 6


def fetch_all():
    durations = []
    for url in urls:
        start = datetime.now()
        requests.get(url)
        end = datetime.now()
        durations.append(end - start)
    return durations


if __name__ == "__main__":
    t0 = datetime.now()
    durations = fetch_all()
    total = datetime.now() - t0

    print(f"Total time: {total}\n")
    for i, dur in enumerate(durations, 1):
        print(f"Request {i}: {dur} sec")
