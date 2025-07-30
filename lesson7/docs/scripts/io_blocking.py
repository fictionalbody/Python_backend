from datetime import datetime

import requests

urls = [
    "https://www.python.org",
    "https://www.openai.com",
    "https://www.amazon.com",
    "https://www.google.com",
    "https://www.apple.com",
    "https://rozetka.com.ua/ua/",
    "https://httpbin.org/delay/1",
]


def fetch_all():
    for url in urls:
        requests.get(url)


if __name__ == "__main__":
    start = datetime.now()
    fetch_all()
    print(f"Wait time: {datetime.now() - start} sec")
