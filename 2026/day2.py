from collections import Counter

key = "roygbv"

def solve1(s):
    res = 0
    for v in s:
        c = key.index(v)
        if c <= res % 6:
            res += 6 - (res % 6) + c
        else:
            res += c - (res % 6)
    return res

def solve2(s):
    res = 0
    counts = Counter(s)

    for _ in range(len(s)):
        for i in reversed(range(1, 7)):
            c = key[(res + i) % 6]
            if counts[c]:
                res += i
                counts[c] -= 1
                break

    return res


s = ""
with open("day2input.txt", "r") as f:
    s = f.readline()

print(solve2(s))