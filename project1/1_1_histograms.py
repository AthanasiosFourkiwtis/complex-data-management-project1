#AM: 4940 FOURKIOTIS ATHANASIOS

def read_ages(filename):
    ages=[]
    with open(filename, "r") as file:
        for line in file:
            parts = line.strip().split()
            if len(parts)>=2:
                try:
                    age = int(parts[1])
                    ages.append(age)
                except:
                    pass
    return ages

ages = read_ages("final_general.dat")

def equi_width_histogram(data_of_ages, number_bins=10):

    min_value = min(data_of_ages)
    max_value = max(data_of_ages)

    width_of_bin = (max_value - min_value) / number_bins

    bins = [] # build the bin boundaries
    for i in range(number_bins + 1):
        bins.append(min_value + i * width_of_bin)

    counts = [0] * number_bins # array [0,0,0,0,0,0,0,0,0,0]

    for current_age in data_of_ages: # walk through the ages
        bin_index = int((current_age - min_value) / width_of_bin) # figure out which bin each age falls into

        if bin_index >= number_bins:
            bin_index = number_bins - 1

        counts[bin_index] += 1

    return bins, counts

def equi_depth_histogram(data_of_ages, num_bins=10):

    sorted_data = sorted(data_of_ages)
    n = len(sorted_data)

    items_per_bin = n // num_bins

    bins = [sorted_data[0]]

    for i in range(1, num_bins):
        position=i * items_per_bin
        bins.append(sorted_data[position])
    bins.append(sorted_data[-1])

    counts = []
    for i in range(num_bins):
        if i < num_bins - 1:
            counts.append(items_per_bin)
        else:
            # the last bin absorbs any leftover values
            remaining = n - (num_bins - 1) * items_per_bin
            counts.append(remaining)

    return bins, counts

def save_histograms(bins_equi_width, counts_equi_width, bins_equi_depth, counts_equi_depth):

    with open("histograms.txt", "w") as f:

        f.write("HISTOGRAMS OF AGES (10 bins)\n")
        f.write("====================================\n\n")

        f.write("EQUI-WIDTH HISTOGRAM\n")

        for i in range(len(counts_equi_width)):
            left = bins_equi_width[i]
            right = bins_equi_width[i+1]
            count = counts_equi_width[i]

            f.write(f"Bin {i+1}: [{left:.2f}, {right:.2f}) = {count} values\n")

        f.write("\nTotal values: " + str(sum(counts_equi_width)) + "\n\n")

        f.write("EQUI-DEPTH HISTOGRAM\n")

        for i in range(len(counts_equi_depth)):
            left = bins_equi_depth[i]
            right = bins_equi_depth[i+1]
            count = counts_equi_depth[i]

            f.write(f"Bin {i+1}: [{left}, {right}) = {count} values\n")

        f.write("\nTotal values: " + str(sum(counts_equi_depth)) + "\n")

    print("Histograms saved to histograms.txt")

if len(ages) > 0:
    print("Youngest age:", min(ages))
    print("Oldest age:", max(ages))
    print("First 10 ages:", ages[:10])

    bins_equi_width, counts_equi_width = equi_width_histogram(ages)
    bins_equi_depth, counts_equi_depth = equi_depth_histogram(ages)

    print("\n# EQUI-WIDTH RESULTS:")
    for i in range(len(counts_equi_width)):
        print(f"Bin {i+1}: [{bins_equi_width[i]:.2f}, {bins_equi_width[i+1]:.2f}) = {counts_equi_width[i]} values")

    print("\n# EQUI-DEPTH results:")
    for i in range(len(counts_equi_depth)):
        print(f"Bin {i+1}: [{bins_equi_depth[i]}, {bins_equi_depth[i+1]}) = {counts_equi_depth[i]} values")


    save_histograms(bins_equi_width, counts_equi_width, bins_equi_depth, counts_equi_depth)
else:
    print("No data found!")


