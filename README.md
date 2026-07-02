# MYE-041 — Project 1: Histograms & Semi-join

First project for **MYE-041 Complex Data Management** (CSE, University of Ioannina).

## What's in here

- `1_1_histograms.py`, `1_2_histograms.py` — histograms (Exercise 1)
- `2_1_semijoin.py`, `2_2_semijoin.py`, `2_3_semijoin.py` — semi-join stuff (Exercise 2)
- `airports.dat.txt`, `routes.dat.txt` — input data (OpenFlights)
- `final_general.dat`, `final_general.col.txt` — extra data
- `Anafora_ask1.pdf` — my report
- `Assignment-1.pdf` — the assignment description

## How to run

Everything runs from inside `project1/`, that's where the data files are:

```bash
cd project1
```

### Exercise 1 — Histograms

**1.1** Builds equi-width and equi-depth histograms of ages (10 bins) from `final_general.dat` and saves them to `histograms.txt`:

```bash
python 1_1_histograms.py
```

**1.2** Estimates how many ages fall in a range `[a, b]` using the histograms and compares with the real count. You have to run `1_1` first:

```bash
python 1_2_histograms.py <a> <b>
# example:
python 1_2_histograms.py 20 40
```

### Exercise 2 — Semi-join

**2.1** Demo of four implementations (sort-merge / hash semi-join & anti-semi-join) on small hardcoded test data:

```bash
python 2_1_semijoin.py
```

**2.2** Sort-merge semi-join on the real data: finds which airports are served by a given aircraft type. Takes the aircraft code as an argument:

```bash
python 2_2_semijoin.py <aircraft_type>
# examples:
python 2_2_semijoin.py 73H
python 2_2_semijoin.py 320
python 2_2_semijoin.py SU9
python 2_2_semijoin.py 737
```

**2.3** Demo of three-way joins (pipelined merge join & three-way sort-merge join) on hardcoded data:

```bash
python 2_3_semijoin.py
```

## Author

Athanasios Fourkiotis (student ID 4940)
