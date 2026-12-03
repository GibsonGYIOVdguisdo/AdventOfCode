from collections import Counter

def solve1(nums):
    res = 1
    for v, _ in Counter(nums).most_common(3):
        res *= v
    return res

def solve2(nums):
    nums = sorted(Counter(nums).items(), key=lambda a: a[::-1])
    res = 1
    for v, _ in nums[:3]:
        res *= v
    return res

with open("day1input.txt", "r") as f:
    nums = [int(v) for v in f.readlines()]

print(solve2(nums))