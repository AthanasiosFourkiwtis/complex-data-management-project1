# AM:4940 FOURKIOTIS ATHANASIOS

import sys

# synarthseis apo 1.1 pou xreiazomai
def diavase_ages(filename):
    ages = []
    with open(filename, "r") as file:
        for line in file:
            kommatia = line.strip().split()
            if len(kommatia) >= 2:
                try:
                    age = int(kommatia[1])
                    ages.append(age)
                except:
                    pass
    return ages


# synarthsh gia na fortwnei ta histograms apo to arxeio
def load_histograms(filename):
    oria_bins_ew = []
    counts_ew = []
    oria_bins_ed = []
    counts_ed = []

    with open(filename, "r") as file:
        flag = None

        for line in file:
            line = line.strip()

            if "EQUI-WIDTH HISTOGRAM" in line:
                flag = "equi_w"
                continue

            if "EQUI-DEPTH HISTOGRAM" in line:
                flag = "equi_d"
                continue

            if line.startswith("Bin"):
                mesa_stin_agkyli = line.split("[")[1].split(")")[0]
                kommatia = mesa_stin_agkyli.split(",")

                left = float(kommatia[0].strip())
                right = float(kommatia[1].strip())

                count_meros = line.split("=")[1]
                count = int(count_meros.split()[0])

                if flag == "equi_w":
                    if oria_bins_ew == []:
                        oria_bins_ew.append(left)
                    oria_bins_ew.append(right)
                    counts_ew.append(count)

                elif flag == "equi_d":
                    if oria_bins_ed == []:
                        oria_bins_ed.append(left)
                    oria_bins_ed.append(right)
                    counts_ed.append(count)

    return oria_bins_ew, counts_ew, oria_bins_ed, counts_ed


def estimate_with_histogram(bins, ages_in_bins, a, b):

    total_age_estimates = 0

    for i in range(len(ages_in_bins)):
        start_of_bin = bins[i]
        end_of_bin = bins[i + 1]
        counter_in_bin = ages_in_bins[i]   # poses hlikies exei to sugkekrimeno bin

        arxi_koinis_perioxhs = max(a, start_of_bin)
        telos_koinis_perioxhs = min(b, end_of_bin)

        if arxi_koinis_perioxhs < telos_koinis_perioxhs:
            bin_range = end_of_bin - start_of_bin
            range_koinis_perioxhs = telos_koinis_perioxhs - arxi_koinis_perioxhs
            pososto_koinis_perioxhs = range_koinis_perioxhs / bin_range

            estimate_from_this_bin = counter_in_bin * pososto_koinis_perioxhs

            total_age_estimates += estimate_from_this_bin

    return total_age_estimates


def actual_count_in_range(data, a, b):
    count = 0
    for value in data:
        if a <= value <= b:
            count += 1
    return count


try:
    if len(sys.argv) != 3:
        print("Χρήση: python 1_2_histograms.py <a> <b>")
        sys.exit()

    a = int(sys.argv[1])
    b = int(sys.argv[2])

    if a > b:
        print("Λάθος: Το a πρέπει να είναι μικρότερο ή ίσο του b!")
        sys.exit()
    else:
        ages = diavase_ages("final_general.dat")
        oria_bins_ew, counts_ew, oria_bins_ed, counts_ed = load_histograms("histograms.txt")

        print("\n" + "-------------------------------------------------------------------------------------------------")
        print("Results:", a, b)

        real_plhthos_ilikiwn = actual_count_in_range(ages, a, b)
        print(f"\nΠραγματικό πλήθος: {real_plhthos_ilikiwn}")

        estimate_e_width = estimate_with_histogram(oria_bins_ew, counts_ew, a, b)
        print(f"\nΕκτίμηση EQUI-WIDTH: {estimate_e_width:.1f}")

        estimate_e_depth = estimate_with_histogram(oria_bins_ed, counts_ed, a, b)
        print(f"Εκτίμηση EQUI-DEPTH: {estimate_e_depth:.1f}")

        error_e_width = abs(estimate_e_width - real_plhthos_ilikiwn)
        error_e_depth = abs(estimate_e_depth - real_plhthos_ilikiwn)

        print(f"\nΑπόλυτο σφάλμα:")
        print(f"Equi-width: {error_e_width:.1f}")
        print(f"Equi-depth: {error_e_depth:.1f}")

        if real_plhthos_ilikiwn > 0:
            percentage_ew = (error_e_width / real_plhthos_ilikiwn) * 100
            percentage_ed = (error_e_depth / real_plhthos_ilikiwn) * 100

            print(f"\nΠοσοστιαίο σφάλμα:")
            print(f"Equi-width: {percentage_ew:.2f}%")
            print(f"Equi-depth: {percentage_ed:.2f}%")

            print("\n" + "----------------------------------------------------------")
            if percentage_ew < percentage_ed:
                print("Το EQUI-WIDTH ήταν καλύτερο!")
            elif percentage_ed < percentage_ew:
                print("Το EQUI-DEPTH ήταν καλύτερο!")
            else:
                print("Και τα δύο έχουν το ίδιο σφάλμα!")

except ValueError:
    print("Λάθος: Δώσε ακέραιους αριθμούς!")
except FileNotFoundError:
    print("Λάθος: Δεν βρέθηκε το histograms.txt ή το final_general.dat")