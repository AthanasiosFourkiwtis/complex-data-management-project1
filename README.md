# MYE-041 — Project 1: Histograms & Semi-join

First project for **MYE-041 Complex Data Management** (CSE, University of Ioannina).

## What the assignment asks

Two independent exercises:

1. **Histograms.** Build equi-width and equi-depth histograms over a column of ages, and then use only the histograms (not the raw data) to estimate how many values fall in a range `[a, b]`. Compare the estimate against the real count and see which histogram type does better.
2. **Semi-join.** Implement semi-join and anti-semi-join with two different techniques (sort-merge and hash), and then use a semi-join on real flight data (OpenFlights) to answer a question like "which airports are served by aircraft type X". There's also a small demo of three-way joins.

## How I solved it

**Exercise 1.** For the equi-width histogram I split the range `[min, max]` into 10 bins of equal width and count how many ages land in each one. For the equi-depth one I sort the values and cut them so every bin holds (roughly) the same number of items — the bin boundaries end up wherever the data is dense. The last bin takes whatever is left over from the integer division.

For the estimation (`1_2`) the idea is the classic uniformity assumption: inside a bin I assume the values are spread evenly, so if the query range overlaps 40% of a bin, I count 40% of that bin's items. I sum this over all the bins the range touches and compare with the real count, printing the absolute and the percentage error for both histograms. Usually equi-depth wins, because its bins adapt to where the data actually is.

**Exercise 2.** The sort-merge version sorts both relations on the join key and walks them with two pointers, advancing whichever side is behind — so each side gets scanned once after sorting. The hash version throws the keys of S into a set and keeps every tuple of R whose key is in the set. Anti-semi-join is just the complement: keep the R tuples that did *not* match. For the flights question (`2_2`) I first filter the routes by aircraft type and then semi-join the airports with the filtered routes on the airport code, which gives exactly the airports that serve that aircraft. I went with sort-merge there since the data comes as plain text files anyway.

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

**1.1** Builds the two histograms of ages (10 bins) from `final_general.dat` and saves them to `histograms.txt`:

```bash
python 1_1_histograms.py
```

**1.2** Estimates how many ages fall in `[a, b]` using the histograms and compares with the real count. You have to run `1_1` first:

```bash
python 1_2_histograms.py <a> <b>
# example:
python 1_2_histograms.py 20 40
```

### Exercise 2 — Semi-join

**2.1** Demo of the four implementations (sort-merge / hash semi-join & anti-semi-join) on small hardcoded test data:

```bash
python 2_1_semijoin.py
```

**2.2** Sort-merge semi-join on the real data: finds which airports are served by a given aircraft type:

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
