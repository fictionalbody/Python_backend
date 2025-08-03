import random
import threading
import time


def random_sleep():
    time.sleep(random.uniform(1, 3))


def eat(philosopher, left_fork_id, right_fork_id):
    print(f"{philosopher} is EATING using forks {left_fork_id} and {right_fork_id}")
    random_sleep()
    print(f"{philosopher} finished eating.")


def think(philosopher):
    print(f"{philosopher} is THINKING.")
    random_sleep()
    print(f"{philosopher} finished thinking.")


def philosopher_action(idx, philosopher, forks, N):
    left_fork_id = idx
    right_fork_id = (idx + 1) % N

    while True:
        think(philosopher)

        first_id, second_id = sorted([left_fork_id, right_fork_id])
        first_fork = forks[first_id]
        second_fork = forks[second_id]

        got_first = first_fork.acquire(timeout=1)

        if not got_first:
            continue
        got_second = second_fork.acquire(timeout=1)

        if not got_second:
            first_fork.release()
            continue

        try:
            eat(philosopher, first_id, second_id)
        finally:
            second_fork.release()
            first_fork.release()


def main():
    philosophers = [
        "Marcus Deltario",
        "Lucius Aurelius",
        "Tiberius Claudius",
        "Sebastian Kronik",
        "Adrian Lyeron",
    ]
    N = len(philosophers)
    forks = [threading.Lock() for _ in range(N)]

    threads = []
    for i in range(N):
        t = threading.Thread(
            target=philosopher_action, args=(i, philosophers[i], forks, N), daemon=True
        )
        threads.append(t)
        t.start()

    time.sleep(30)
    print("Dinner is over")


if __name__ == "__main__":
    main()
