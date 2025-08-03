import time

import requests
from requests.exceptions import RequestException

from imgs_urls import IMGS_URLS


def download_images(imgs_urls):
    for url in imgs_urls:
        start_time = time.time()
        try:
            requests.get(url)
        except RequestException as e:
            print(f"HTTP error occurred: {e}")

        total_time = time.time() - start_time
        print("Request time", total_time)


if __name__ == "__main__":
    start = time.time()
    download_images(IMGS_URLS)
    print(f"Total time: {time.time() - start}")
