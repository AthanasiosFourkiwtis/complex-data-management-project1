# MYE-041 — Project 1: Histograms & Semi-join

First assignment for **MYE-041 Complex Data Management**, Department of Computer Science & Engineering, University of Ioannina.

## Contents

- `1_1_histograms.py`, `1_2_histograms.py` — Histogram construction (Exercise 1)
- `2_1_semijoin.py`, `2_2_semijoin.py`, `2_3_semijoin.py` — Semi-join implementations (Exercise 2)
- `airports.dat.txt`, `routes.dat.txt` — Input data (OpenFlights)
- `final_general.dat`, `final_general.col.txt` — Additional data
- `Anafora_ask1.pdf` — Project report
- `Assignment-1.pdf` — Assignment handout

## Usage

All scripts are meant to be run from the `project1/` directory, where the data files live:

```bash
cd project1
```

### Exercise 1 — Histograms

**1.1** Builds equi-width and equi-depth histograms of ages (10 bins) from `final_general.dat` and writes the results to `histograms.txt`:

```bash
python 1_1_histograms.py
```

**1.2** Estimates how many ages fall within a range `[a, b]` using the histograms, and compares the estimate against the true count. **Requires** `1_1` to have been run first:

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

**2.2** Sort-merge semi-join over real data: finds the airports served by a given aircraft type. Takes the aircraft code as its single argument:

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
