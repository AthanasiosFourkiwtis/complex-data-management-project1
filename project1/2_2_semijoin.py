#AM 4940 FOURKIOTIS ATHANASIOS

import sys

def load_airports(filename="airports.dat.txt"):
    airports = []
    try:
        with open(filename, 'r', encoding='utf-8') as thisfile:
            for line in thisfile:
                parts = line.strip().split(',')
                if len(parts) >= 1:
                    cleaned = []
                    for p in parts:
                        cleaned.append(p.strip('"'))
                    airports.append(tuple(cleaned))
        print(f"Loaded {len(airports)} airports")
    except FileNotFoundError:
        print(f"File {filename} not found")
    return airports

def load_routes(filename="routes.dat.txt"):
    routes = []
    try:
        with open(filename, 'r', encoding='utf-8') as thisfile:
            for line in thisfile:
                parts = line.strip().split(',')
                if len(parts) >= 9:
                    routes.append(tuple(parts))
        print(f"Loaded {len(routes)} routes")
    except FileNotFoundError:
        print(f"File {filename} not found")
    return routes


def filter_routes_by_aircraft_type(routes, aircraft_type):
    filtered = []
    for route in routes:
        airplane_types = route[-1].split()
        if aircraft_type in airplane_types:
            filtered.append(route)
    return filtered

def sort_merge_semijoin(airports, routes, join_attr_airports=0, join_attr_routes=5):
    def get_airport_code(x):
        return x[0]

    def get_route_dest(x):
        return x[5]

    airports_sorted = sorted(airports, key=get_airport_code)
    routes_sorted = sorted(routes, key=get_route_dest)
    result = []
    i = j = 0

    while i < len(airports_sorted) and j < len(routes_sorted):
        airport_code = get_airport_code(airports_sorted[i])
        route_dest = get_route_dest(routes_sorted[j])

        if airport_code < route_dest:
            i += 1
        elif airport_code > route_dest:
            j += 1
        else:
            current_code = airport_code

            while i < len(airports_sorted) and airports_sorted[i][join_attr_airports] == current_code:
                if airports_sorted[i] not in result:
                    result.append(airports_sorted[i])
                i += 1

            while j < len(routes_sorted) and routes_sorted[j][join_attr_routes] == current_code:
                j += 1

    return result

def print_airports(airports, title):
    print("\n" + title)
    print("-----------------------------------------------------------------------------------------------")

    for i, airp in enumerate(airports):
        code = airp[0]
        name = airp[1]
        city = airp[2]
        country = airp[3]

        print(i+1, "-", code, "-", name, "-", city, "-", country)

    print("------------------------------------------------------------------------------------------------")
    print("Total:", len(airports))


def main():
    if len(sys.argv) != 2:
        print("\nError: no aircraft type given!")
        print("Usage: python 2_2_semijoin.py <aircraft_type>")
        print("Examples:")
        print("python 2_2_semijoin.py 73H")
        print("python 2_2_semijoin.py 320")
        print("python 2_2_semijoin.py SU9")
        print("python 2_2_semijoin.py 737")
        return

    aircraft_type = sys.argv[1]
    print(f"\nSearching for aircraft type: {aircraft_type}")

    airports = load_airports()
    routes = load_routes()

    if len(airports) == 0 or len(routes) == 0:
        print("\nError: data files could not be loaded!")
        return

    print(f"Airports: {len(airports)}")
    print(f"Routes: {len(routes)}")

    filtered = filter_routes_by_aircraft_type(routes, aircraft_type)
    print(f"Found {len(filtered)} routes")

    if len(filtered) == 0:
        print(f"\nNo routes operate aircraft type {aircraft_type}")
        return

    print(f"\nRunning semijoin (airports against the filtered routes)...")
    result = sort_merge_semijoin(airports, filtered)

    title = f"AIRPORTS SERVED BY AIRCRAFT TYPE {aircraft_type}"
    print_airports(result, title)


if __name__ == "__main__":
    main()
