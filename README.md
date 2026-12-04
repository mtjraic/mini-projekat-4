# Mini projekat 4 – Optimizacija i skaliranje

## 1. Opis projekta

Cilj projekta je optimizacija Python programa i ispitivanje mogućnosti paralelne obrade podataka pomoću Dask biblioteke.

Projekat se sastoji iz dva glavna dijela:
- Optimizacija Monte Carlo algoritma za približno izračunavanje broja π pomoću NumPy biblioteke.
- Poređenje Pandas i Dask biblioteka i ispitivanje uticaja broja radnika na brzinu obrade podataka.

## 2. Profilisanje programa

Za početak je napravljen Monte Carlo algoritam u običnom Python-u.

Za profilisanje je korišćena biblioteka `cProfile`. Rezultati su pokazali da najveći dio vremena odlazi na izvršavanje petlje i pozivanje funkcije `random.random()`.

Zabilježeno je približno 10 miliona poziva funkcije `random()`, što predstavlja značajan dio ukupnog vremena izvršavanja.

## 3. Optimizacija pomoću NumPy biblioteke

Početna Python verzija upoređena je sa optimizovanom verzijom koja koristi NumPy i vektorizovane operacije.

Mjerenje je izvršeno pomoću `timeit.repeat`, uz tri ponavljanja i računanje medijane.

| Verzija | Vrijeme izvršavanja |
|---|---:|
| Python | 1.0343 s |
| NumPy | 0.1545 s |

**Ostvareno ubrzanje: 6.69x**

Uslov ubrzanja od najmanje 5x je ispunjen.

Obje verzije daju približnu vrijednost broja π. Rezultati nijesu potpuno isti jer se koriste različiti generatori slučajnih brojeva.

## 4. Obrada podataka pomoću Pandas i Dask biblioteka

Za testiranje je generisano 10 Parquet fajlova sa ukupno 2 miliona redova.

Podaci sadrže sljedeće kolone:
- zemlja,
- iznos,
- vrijeme.

Zadatak je bio izračunavanje prosječnog iznosa po zemlji.

Dobijeni rezultati:

| Zemlja | Prosječan iznos |
|---|---:|
| Crna Gora | 504.887024 |
| Hrvatska | 504.970664 |
| Italija | 504.886852 |
| Njemačka | 505.246827 |
| Srbija | 505.149510 |

Poređenje vremena izvršavanja:

| Biblioteka | Vrijeme |
|---|---:|
| Pandas | 0.2435 s |
| Dask | 0.3390 s |

U ovom slučaju Pandas je bio brži. Razlog je dodatno opterećenje koje Dask ima zbog organizacije paralelne obrade. Kod manjih skupova podataka to opterećenje može biti veće od koristi paralelizacije.

## 5. Skaliranje pomoću Dask biblioteke

Testirano je izvršavanje sa 1, 2 i 4 radnika. Za svaku konfiguraciju izvršeno je zagrijavanje, a zatim tri mjerenja. Kao rezultat korišćena je medijana vremena.

| Broj radnika | Vrijeme izvršavanja | Ubrzanje |
|---:|---:|---:|
| 1 | 0.4203 s | 1.00x |
| 2 | 0.2773 s | 1.52x |
| 4 | 0.1885 s | 2.23x |

Rezultati pokazuju da se vrijeme izvršavanja smanjuje povećanjem broja radnika. Najbolji rezultat ostvaren je sa četiri radnika.

### Grafik ubrzanja

Grafik prikazuje izmjereno ubrzanje u poređenju sa idealnim linearnim ubrzanjem.

![Grafik ubrzanja](grafik_ubrzanja.png)

## 6. Amdahlov zakon

Na osnovu izmjerenih rezultata primijenjen je Amdahlov zakon.

Dobijena procjena:
- Procijenjeni paralelni dio programa: **70.78%**
- Teorijsko maksimalno ubrzanje: **3.42x**

Rezultat pokazuje da sekvencijalni dio programa ograničava ukupno moguće ubrzanje, čak i kada se povećava broj radnika.

## 7. Zaključak

Optimizacijom Monte Carlo algoritma pomoću NumPy biblioteke ostvareno je ubrzanje od 6.69x, čime je ispunjen traženi uslov od najmanje 5x.

Poređenje Pandas i Dask biblioteka pokazalo je da Dask nije uvijek brži, posebno kod manjih skupova podataka zbog dodatnog opterećenja paralelne obrade.

Testiranje skaliranja pokazalo je da se sa povećanjem broja radnika vrijeme izvršavanja smanjuje. Sa četiri radnika ostvareno je ubrzanje od 2.23x u odnosu na jednog radnika.

Na osnovu rezultata može se zaključiti da optimizacija i paralelna obrada mogu značajno poboljšati performanse, ali njihov efekat zavisi od veličine podataka i karakteristika zadatka.

## 8. Korišćeni alati i biblioteke

- Python
- NumPy
- Pandas
- Dask
- PyArrow
- Matplotlib
- cProfile
- timeit

## 9. Pokretanje projekta

Prvo je potrebno instalirati biblioteke:

```bash
pip install -r requirements.txt
```

Generisanje podataka:

```bash
python priprema_podataka.py
```

Profilisanje programa:

```bash
python profilisanje.py
```

Poređenje Python i NumPy verzije:

```bash
python ubrzanje.py
```

Poređenje Pandas i Dask verzije:

```bash
python poredjenje.py
```

Testiranje skaliranja i Amdahlov zakon:

```bash
python skaliranje.py
```

Prikaz grafika:

```bash
python grafik.py
```

## 10. Upotreba AI alata

AI alat je korišćen kao umjerena pomoć tokom izrade projekta, prvenstveno za razumijevanje zahtjeva, pronalaženje mogućih načina optimizacije, otklanjanje grešaka i organizaciju dokumentacije.

Primjeri korišćenih promptova:
- Kako profilisati Python funkciju pomoću cProfile?
- Kako optimizovati Monte Carlo algoritam pomoću NumPy biblioteke?
- Kako uporediti Pandas i Dask?
- Kako izmjeriti ubrzanje pri korišćenju različitog broja Dask radnika?
- Kako primijeniti Amdahlov zakon na rezultate mjerenja?