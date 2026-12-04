
import random
import timeit
import statistics

from main import monte_carlo_pi
from numpy_verzija import monte_carlo_pi_numpy

N = 5_000_000


def pokreni_python():
    random.seed(42)
    return monte_carlo_pi(N)


def pokreni_numpy():
    return monte_carlo_pi_numpy(N)


# Mjerenje tri puta
python_vremena = timeit.repeat(
    pokreni_python,
    repeat=3,
    number=1
)

numpy_vremena = timeit.repeat(
    pokreni_numpy,
    repeat=3,
    number=1
)

# Medijana vremena
python_vrijeme = statistics.median(python_vremena)
numpy_vrijeme = statistics.median(numpy_vremena)

# Rezultati algoritama
python_pi = pokreni_python()
numpy_pi = pokreni_numpy()

ubrzanje = python_vrijeme / numpy_vrijeme

print("\nPOREĐENJE PYTHON I NUMPY")
print("-" * 55)
print(f"{'Verzija':<15}{'Vrijeme (s)':<18}{'Vrijednost pi'}")
print("-" * 55)
print(f"{'Python':<15}{python_vrijeme:<18.4f}{python_pi:.7f}")
print(f"{'NumPy':<15}{numpy_vrijeme:<18.4f}{numpy_pi:.7f}")
print("-" * 55)
print(f"Ubrzanje: {ubrzanje:.2f}x")

if ubrzanje >= 5:
    print("Uslov ubrzanja od 5x je ispunjen.")
else:
    print("Ubrzanje je manje od traženih 5x.")
