from collections import defaultdict, deque


class RateLimiter:
    def __init__(self, limit: int, window_seconds: int):
        self.limit = limit
        self.window = window_seconds
        self.history: dict[str, deque[int]] = defaultdict(deque)

    def allow(self, ip: str, timestamp: int) -> bool:
        dq = self.history[ip]
        cutoff = timestamp - self.window

        while dq and dq[0] <= cutoff:
            dq.popleft()

        print(f"timestamp={timestamp}, ip={ip}, before={list(dq)}")

        if len(dq) < self.limit:
            dq.append(timestamp)
            print(f"  allowed -> after={list(dq)}")
            return True
        else:
            print(f"  blocked -> after={list(dq)}")
            return False


def main():
    limiter = RateLimiter(limit=2, window_seconds=60)

    assert limiter.allow("1.2.3.4", 100)
    assert limiter.allow("1.2.3.4", 110)
    assert not limiter.allow("1.2.3.4", 115)
    assert limiter.allow("1.2.3.5", 120)
    assert limiter.allow("1.2.3.4", 161)


if __name__ == "__main__":
    main()
