import heapq
from collections import defaultdict


class RateLimiter:
    def __init__(self, limit: int, window_seconds: int):
        self.limit = limit
        self.window = window_seconds
        self.history = defaultdict(list)

    def allow(self, ip: str, timestamp: int) -> bool:
        heap = self.history[ip]
        cutoff = timestamp - self.window

        while heap and heap[0] <= cutoff:
            heapq.heappop(heap)

        if len(heap) < self.limit:
            heapq.heappush(heap, timestamp)
            print(f"  allowed -> heap_after={heap[:]}")
            return True
        else:
            print(f"  blocked -> heap_after={heap[:]}")
            return False


def main():
    limiter = RateLimiter(limit=2, window_seconds=60)

    assert limiter.allow("1.2.3.4", 100)
    assert limiter.allow("1.2.3.4", 110)
    assert not limiter.allow("1.2.3.4", 115)
    assert limiter.allow("1.2.3.5", 120)
    assert limiter.allow("1.2.3.4", 161)

    print("\n--- Unsorted---")
    assert limiter.allow("2.2.2.2", 200)
    assert limiter.allow("2.2.2.2", 180)
    assert not limiter.allow("2.2.2.2", 239)
    assert limiter.allow("2.2.2.2", 241)


if __name__ == "__main__":
    main()
