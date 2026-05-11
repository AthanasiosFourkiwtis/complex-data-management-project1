# MYE-041 — Project 1: Histograms & Semi-join

Πρώτη εργασία στο μάθημα **ΜΥΕ-041 Διαχείριση Σύνθετων Δεδομένων**, Τμήμα Μηχανικών Η/Υ & Πληροφορικής, Πανεπιστήμιο Ιωαννίνων.

## Περιεχόμενα

- `1_1_histograms.py`, `1_2_histograms.py` — Υπολογισμός ιστογραμμάτων (Άσκηση 1)
- `2_1_semijoin.py`, `2_2_semijoin.py`, `2_3_semijoin.py` — Υλοποίηση semi-join (Άσκηση 2)
- `airports.dat.txt`, `routes.dat.txt` — Δεδομένα εισόδου (OpenFlights)
- `final_general.dat`, `final_general.col.txt` — Επιπλέον δεδομένα
- `Anafora_ask1.pdf` — Αναφορά εργασίας
- `Assignment-1.pdf` — Εκφώνηση

## Εκτέλεση

Όλα τα scripts τρέχουν από τον φάκελο `project1/` (όπου βρίσκονται και τα data files):

```bash
cd project1
```

### Άσκηση 1 — Ιστογράμματα

**1.1** Υπολογισμός equi-width & equi-depth ιστογραμμάτων ηλικιών (10 bins) από το `final_general.dat`. Αποθηκεύει αποτελέσματα στο `histograms.txt`:

```bash
python 1_1_histograms.py
```

**1.2** Εκτίμηση πλήθους ηλικιών σε διάστημα `[a, b]` με χρήση των ιστογραμμάτων + σύγκριση με πραγματική τιμή. **Απαιτεί** να έχει τρέξει πρώτα το `1_1`:

```bash
python 1_2_histograms.py <a> <b>
# παράδειγμα:
python 1_2_histograms.py 20 40
```

### Άσκηση 2 — Semi-join

**2.1** Demo τεσσάρων υλοποιήσεων (sort-merge / hash semijoin & antisemijoin) με μικρά hardcoded δεδομένα ελέγχου:

```bash
python 2_1_semijoin.py
```

**2.2** Sort-merge semijoin πάνω σε πραγματικά δεδομένα: βρίσκει αεροδρόμια που εξυπηρετούν δεδομένο τύπο αεροσκάφους. Παίρνει 1 όρισμα τον κωδικό αεροσκάφους:

```bash
python 2_2_semijoin.py <aircraft_type>
# παραδείγματα:
python 2_2_semijoin.py 73H
python 2_2_semijoin.py 320
python 2_2_semijoin.py SU9
python 2_2_semijoin.py 737
```

**2.3** Demo three-way join (pipelined merge join & three-way sort-merge join) με hardcoded δεδομένα:

```bash
python 2_3_semijoin.py
```

## Συγγραφέας

Αθανάσιος Φουρκιώτης (AM 4940)
