
import cProfile
import pstats

from main import monte_carlo_pi


def test():
    monte_carlo_pi(5_000_000)


profiler = cProfile.Profile()
profiler.enable()

test()

profiler.disable()

stats = pstats.Stats(profiler)
stats.sort_stats("cumulative")
stats.print_stats(10)
