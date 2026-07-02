# Complex Data Management, Project 1: Histograms & Semi-join

First project for the Complex Data Management course (CSE, University of Ioannina).

## What the assignment asks

There are two independent exercises. The first one is about histograms: build equi-width and equi-depth histograms over a column of ages, and then use only the histograms, not the raw data, to estimate how many values fall inside a range. The estimate gets compared against the real count to see which histogram type does better. The second one is about semi-joins: implement semi-join and anti-semi-join with two different techniques, sort-merge and hash, and then use a semi-join on real flight data from OpenFlights to answer a question like which airports are served by aircraft type X. There is also a small demo of three-way joins at the end.

## How I solved it

For the histograms, the equi-width one splits the range from min to max into 10 bins of equal width and counts how many ages land in each. The equi-depth one sorts the values and cuts them so that every bin holds roughly the same number of items, which means the bin boundaries end up wherever the data is dense. The last bin absorbs whatever is left over from the integer division. The estimation script works with the classic uniformity assumption: inside a bin I assume the values are spread evenly, so if the query range overlaps 40% of a bin I count 40% of that bin's items, sum this over all the bins the range touches, and compare with the real count. It prints the absolute and the percentage error for both histograms, and usually equi-depth wins because its bins adapt to where the data actually is.

For the semi-joins, the sort-merge version sorts both relations on the join key and walks them with two pointers, advancing whichever side is behind, so after the sorting each side gets scanned exactly once. The hash version throws the keys of S into a set and keeps every tuple of R whose key is in the set. Anti-semi-join is just the complement, keep the R tuples that did not match. For the flights question I first filter the routes by aircraft type and then semi-join the airports with the filtered routes on the airport code, which gives exactly the airports serving that aircraft.

## What's in here

The two histogram scripts are `1_1_histograms.py` and `1_2_histograms.py`, and the semi-join ones are `2_1_semijoin.py`, `2_2_semijoin.py` and `2_3_semijoin.py`. The input data comes from OpenFlights (`airports.dat.txt` and `routes.dat.txt`) plus the age data in `final_general.dat`. My report is `Anafora_ask1.pdf` and the assignment description is `Assignment-1.pdf`.

## How to run

Everything runs from inside `project1/`, that's where the data files are:

```bash
cd project1
```

The first script builds the two histograms of ages (10 bins) from `final_general.dat` and saves them to `histograms.txt`:

```bash
python 1_1_histograms.py
```

The second one estimates how many ages fall in a range and compares with the real count. You have to run the first one before it:

```bash
python 1_2_histograms.py 20 40
```

For the semi-joins, `2_1` is a demo of the four implementations on small hardcoded test data, `2_2` runs the sort-merge semi-join on the real data and takes the aircraft code as an argument, and `2_3` is the three-way join demo:

```bash
python 2_1_semijoin.py
python 2_2_semijoin.py 73H
python 2_3_semijoin.py
```

Other aircraft codes that work well as examples are 320, SU9 and 737.

## Author

Athanasios Fourkiotis (student ID 4940)
