# AM:4940 FOURKIOTIS ATHANASIOS

import sys

# helper functions carried over from 1.1
def read_ages(filename):
    ages = []
    with open(filename, "r") as file:
        for line in file:
            parts = line.strip().split()
            if len(parts) >= 2:
                try:
                    age = int(parts[1])
                    ages.append(age)
                except:
                    pass
    return ages


# loads the histograms back from the file
def load_histograms(filename):
    bin_bounds_ew = []
    counts_ew = []
    bin_bounds_ed = []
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
                inside_brackets = line.split("[")[1].split(")")[0]
                parts = inside_brackets.split(",")

                left = float(parts[0].strip())
                right = float(parts[1].strip())

                count_part = line.split("=")[1]
                count = int(count_part.split()[0])

                if flag == "equi_w":
                    if bin_bounds_ew == []:
                        bin_bounds_ew.append(left)
                    bin_bounds_ew.append(right)
                    counts_ew.append(count)

                elif flag == "equi_d":
                    if bin_bounds_ed == []:
                        bin_bounds_ed.append(left)
                    bin_bounds_ed.append(right)
                    counts_ed.append(count)

    return bin_bounds_ew, counts_ew, bin_bounds_ed, counts_ed


def estimate_with_histogram(bins, ages_in_bins, a, b):

    total_age_estimates = 0

    for i in range(len(ages_in_bins)):
        start_of_bin = bins[i]
        end_of_bin = bins[i + 1]
        counter_in_bin = ages_in_bins[i]   # how many ages this bin holds

        overlap_start = max(a, start_of_bin)
        overlap_end = min(b, end_of_bin)

        if overlap_start < overlap_end:
            bin_range = end_of_bin - start_of_bin
            overlap_range = overlap_end - overlap_start
            overlap_fraction = overlap_range / bin_range

            estimate_from_this_bin = counter_in_bin * overlap_fraction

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
        print("Usage: python 1_2_histograms.py <a> <b>")
        sys.exit()

    a = int(sys.argv[1])
    b = int(sys.argv[2])

    if a > b:
        print("Error: a must be less than or equal to b!")
        sys.exit()
    else:
        ages = read_ages("final_general.dat")
        bin_bounds_ew, counts_ew, bin_bounds_ed, counts_ed = load_histograms("histograms.txt")

        print("\n" + "-------------------------------------------------------------------------------------------------")
        print("Results:", a, b)

        actual_age_count = actual_count_in_range(ages, a, b)
        print(f"\nActual count: {actual_age_count}")

        estimate_e_width = estimate_with_histogram(bin_bounds_ew, counts_ew, a, b)
        print(f"\nEQUI-WIDTH estimate: {estimate_e_width:.1f}")

        estimate_e_depth = estimate_with_histogram(bin_bounds_ed, counts_ed, a, b)
        print(f"EQUI-DEPTH estimate: {estimate_e_depth:.1f}")

        error_e_width = abs(estimate_e_width - actual_age_count)
        error_e_depth = abs(estimate_e_depth - actual_age_count)

        print(f"\nAbsolute error:")
        print(f"Equi-width: {error_e_width:.1f}")
        print(f"Equi-depth: {error_e_depth:.1f}")

        if actual_age_count > 0:
            percentage_ew = (error_e_width / actual_age_count) * 100
            percentage_ed = (error_e_depth / actual_age_count) * 100

            print(f"\nRelative error:")
            print(f"Equi-width: {percentage_ew:.2f}%")
            print(f"Equi-depth: {percentage_ed:.2f}%")

            print("\n" + "----------------------------------------------------------")
            if percentage_ew < percentage_ed:
                print("EQUI-WIDTH did better!")
            elif percentage_ed < percentage_ew:
                print("EQUI-DEPTH did better!")
            else:
                print("Both have the same error!")

except ValueError:
    print("Error: arguments must be integers!")
except FileNotFoundError:
    print("Error: histograms.txt or final_general.dat not found")
