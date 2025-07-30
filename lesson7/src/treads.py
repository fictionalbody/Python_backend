import concurrent.futures as futures
import time

import requests
from requests.exceptions import RequestException

from imgs_urls import IMGS_URLS


def make_request(url):
    start_time = time.time()
    try:
        requests.get(url)
    except RequestException as e:
        print(f"HTTP error occurred: {e}")

    total_time = time.time() - start_time
    print("Request time", total_time)


if __name__ == "__main__":
    start = time.time()
    with futures.ThreadPoolExecutor() as executor:
        executor.map(make_request, IMGS_URLS)
    print(f"Total time: {time.time() - start}")
