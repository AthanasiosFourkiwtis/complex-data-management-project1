
#AM 4940 FOURKIOTIS ATHANASIOS

def pipelined_merge_join(r, s, t):
    apotelesma1 = []
    i = j = k = 0

    while i < len(r) and j < len(s):
        if r[i][0] < s[j][0]:
            i += 1
        elif r[i][0] > s[j][0]:
            j += 1
        else:
            current = r[i][0]

            r_list = []
            while i < len(r) and r[i][0] == current:
                r_list.append(r[i])
                i += 1

            s_list = []
            while j < len(s) and s[j][0] == current:
                s_list.append(s[j])
                j += 1

            t_list = []
            temp_k = k
            while temp_k < len(t) and t[temp_k][0] < current:
                temp_k += 1
            while temp_k < len(t) and t[temp_k][0] == current:
                t_list.append(t[temp_k])
                temp_k += 1

            for r_item in r_list:
                for s_item in s_list:
                    for t_item in t_list:
                        apotelesma1.append((current, r_item[1], s_item[1], t_item[1]))

    return apotelesma1


def three_way_sort_merge_join(r, s, t):
    apotelesma2 = []
    i = j = k = 0

    while i < len(r) and j < len(s) and k < len(t):
        r_key = r[i][0]
        s_key = s[j][0]
        t_key = t[k][0]

        min_key = min(r_key, s_key, t_key)

        if r_key == min_key and s_key == min_key and t_key == min_key:
            current = min_key

            r_list = []
            while i < len(r) and r[i][0] == current:
                r_list.append(r[i])
                i += 1

            s_list = []
            while j < len(s) and s[j][0] == current:
                s_list.append(s[j])
                j += 1

            t_list = []
            while k < len(t) and t[k][0] == current:
                t_list.append(t[k])
                k += 1

            for r_item in r_list:
                for s_item in s_list:
                    for t_item in t_list:
                        apotelesma2.append((current, r_item[1], s_item[1], t_item[1]))
        else:
            if r_key == min_key:
                i += 1
            if s_key == min_key:
                j += 1
            if t_key == min_key:
                k += 1

    return apotelesma2


r = [(1, 'b1'), (2, 'b2'), (3, 'b3'), (4, 'b4')]
s = [(1, 'c1'), (1, 'c2'), (2, 'c3'), (3, 'c4')]
t = [(1, 'd1'), (2, 'd2'), (3, 'd3'), (5, 'd4')]

r.sort()
s.sort()
t.sort()

print("1. PIPELINED MERGE JOIN")
apotelesma1 = pipelined_merge_join(r, s, t)
print(f"Apotelesma: {apotelesma1}")

print("\n2. THREE-WAY SORT-MERGE JOIN")
apotelesma2 = three_way_sort_merge_join(r, s, t)
print(f"Apotelesma: {apotelesma2}")

anamomeno = [
    (1, 'b1', 'c1', 'd1'),
    (1, 'b1', 'c2', 'd1'),
    (2, 'b2', 'c3', 'd2'),
    (3, 'b3', 'c4', 'd3')
]

print(f"\nAnamenomeno: {anamomeno}")

if sorted(apotelesma1) == sorted(anamomeno):
    print("Pipelined join: SWSTO")
else:
    print("Pipelined join: LATHOS")

if sorted(apotelesma2) == sorted(anamomeno):
    print("3-way join: SWSTO")
else:
    print("3-way join: LATHOS")