
import json
import matplotlib.pyplot as plt

with open("rezultati.json", "r", encoding="utf-8") as fajl:
    rezultati = json.load(fajl)

radnici = [r["radnici"] for r in rezultati]
ubrzanje = [r["ubrzanje"] for r in rezultati]

plt.figure(figsize=(8, 5))

plt.plot(
    radnici,
    ubrzanje,
    marker="o",
    linewidth=2,
    label="Izmjereno ubrzanje"
)

plt.plot(
    radnici,
    radnici,
    linestyle="--",
    marker="x",
    label="Idealno ubrzanje"
)

for x, y in zip(radnici, ubrzanje):
    plt.annotate(
        f"{y:.2f}x",
        (x, y),
        textcoords="offset points",
        xytext=(0, 8),
        ha="center"
    )

plt.title("Dask - ubrzanje u zavisnosti od broja radnika")
plt.xlabel("Broj radnika")
plt.ylabel("Ubrzanje")
plt.xticks(radnici)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("grafik_ubrzanja.png", dpi=150)
plt.show()
