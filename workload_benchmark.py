import csv
import platform
import random
import statistics
import time

SIZES = {
    "small": 100_000,
    "medium": 1_000_000,
    "large": 10_000_000
}

REPEATS = 3


def sum_of_squares(n):
    total = 0

    for i in range(n):
        total += i * i

    return total


def measure_sum_of_squares(n):
    start = time.perf_counter()

    sum_of_squares(n)

    return time.perf_counter() - start


def measure_sort_random(n):
    data = [random.random() for _ in range(n)]

    start = time.perf_counter()

    data.sort()

    return time.perf_counter() - start


TASKS = {
    "sum_of_squares": measure_sum_of_squares,
    "sort_random": measure_sort_random
}


def main():

    print(
        "Python",
        platform.python_version(),
        platform.system(),
        platform.machine()
    )

    print("Repeats per size:", REPEATS)

    rows = []

    for task_name, measure in TASKS.items():

        for label, n in SIZES.items():

            runs = [measure(n) for _ in range(REPEATS)]

            mean = statistics.mean(runs)
            best = min(runs)

            rows.append([
                task_name,
                label,
                n,
                round(mean, 4),
                round(best, 4)
            ])

            print(
                f"{task_name:15} {label:7} "
                f"n={n:>10,} "
                f"mean={mean:.4f}s "
                f"best={best:.4f}s"
            )

    with open("results.csv", "w", newline="") as f:

        w = csv.writer(f)

        w.writerow([
            "task",
            "size_label",
            "n",
            "mean_seconds",
            "best_seconds"
        ])

        w.writerows(rows)

    print("Saved results.csv")


if __name__ == "__main__":
    main()