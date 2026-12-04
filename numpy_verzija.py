
import numpy as np
import time


def monte_carlo_pi_numpy(n):
    rng = np.random.default_rng(42)

    x = rng.random(n)
    y = rng.random(n)

    inside = np.sum(x * x + y * y <= 1)

    return 4 * inside / n


if __name__ == "__main__":
    n = 5_000_000

    start = time.perf_counter()
    rezultat = monte_carlo_pi_numpy(n)
    vrijeme = time.perf_counter() - start

    print(f"Broj tacaka: {n}")
    print(f"Priblizna vrijednost broja pi: {rezultat}")
    print(f"Vrijeme izvrsavanja: {vrijeme:.4f} sekundi")
