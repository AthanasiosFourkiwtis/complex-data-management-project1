#AM 4940 ATHANASIOS FOURKIOTIS

def sort_merge_semijoin(r, s):
    r_sorted = sorted(r)
    s_sorted = sorted(s)

    result = []
    i = j = 0

    while i < len(r_sorted) and j < len(s_sorted):
        r_key = r_sorted[i][0]
        s_key = s_sorted[j][0]

        if r_key < s_key:
            i += 1
        elif r_key > s_key:
            j += 1
        else:
            current = r_key

            while i < len(r_sorted) and r_sorted[i][0] == current:
                result.append(r_sorted[i])
                i += 1

            while j < len(s_sorted) and s_sorted[j][0] == current:
                j += 1

    return result

def hash_semijoin(r, s):
    s_keys = set()
    for y in s:
        s_keys.add(y[0])

    result = []
    for x in r:
        if x[0] in s_keys:
            result.append(x)

    return result

def sort_merge_antisemijoin(r, s):
    semijoin = sort_merge_semijoin(r, s)

    semijoin_set = set(semijoin)

    result = []
    for k in r:
        if k not in semijoin_set:
            result.append(k)

    return result

def hash_antisemijoin(r, s):
    semijoin = hash_semijoin(r, s)
    semijoin_set = set(semijoin)

    result = []
    for k in r:
        if k not in semijoin_set:
            result.append(k)

    return result

r = [(1,2), (1,4), (2,5)]
s = [(1,'a'), (1,'c'), (3,'a')]

res1 = sort_merge_semijoin(r, s)
print(f"\nsort_merge_semijoin = {res1}")
print(f"   Expected: {(1,2), (1,4)} → {'Correct ' if set(res1) == {(1,2),(1,4)} else 'Wrong'}")

res2 = hash_semijoin(r, s)
print(f"\nhash_semijoin = {res2}")
print(f"   Expected: {(1,2), (1,4)} → {'Correct' if set(res2) == {(1,2),(1,4)} else 'Wrong'}")

res3 = sort_merge_antisemijoin(r, s)
print(f"\nsort_merge_antisemijoin = {res3}")
print(f"   Expected: {(2,5)} → {'Correct' if set(res3) == {(2,5)} else 'Wrong'}")

res4 = hash_antisemijoin(r, s)
print(f"\nhash_antisemijoin = {res4}")
print(f"   Expected: {(2,5)} → {'Correct' if set(res4) == {(2,5)} else 'Wrong'}")

