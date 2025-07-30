# scripts/thread_race.py
import random
import threading
import time

counter = 0

lock = threading.Lock()


def increment():
    global counter
    for _ in range(100_000):
        val = counter
        # time.sleep(0)

        # if _ % random.randint(1, 100) == 0:
        #     time.sleep(0.0001)
        counter = val + 1


# def increment():
#     global counter
#     for _ in range(100_000):
#         if _ % random.randint(1, 100) == 0:
#             time.sleep(0.0001)
#         with lock:
#             val = counter
#             counter = val + 1


threads = [threading.Thread(target=increment) for _ in range(20)]

for t in threads:
    t.start()
for t in threads:
    t.join()

print(f"Counter {counter}")
