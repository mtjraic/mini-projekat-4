
import random
import time


def monte_carlo_pi(n):
    inside = 0

    for _ in range(n):
        x = random.random()
        y = random.random()

        if x * x + y * y <= 1:
            inside += 1

    return 4 * inside / n


if __name__ == "__main__":
    n = 5_000_000

    start = time.perf_counter()
    rezultat = monte_carlo_pi(n)
    vrijeme = time.perf_counter() - start

    print(f"Broj tacaka: {n}")
    print(f"Priblizna vrijednost broja pi: {rezultat}")
    print(f"Vrijeme izvrsavanja: {vrijeme:.4f} sekundi")
