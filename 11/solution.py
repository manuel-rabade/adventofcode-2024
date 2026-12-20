# Part 2 solution shared by someone from the audience after my talk
# at PythonCDMX on February 11, 2025: recursion + memoization.

import sys
from functools import cache

@cache
def count(x, i):
    if i == 0: return 1

    xs = str(x)
    if x == 0:
        return count(1, i-1)
    elif len(xs) % 2 == 0:
        m = len(xs) // 2
        a, b = int(xs[:m]), int(xs[m:])
        return count(a, i-1) + count(b, i-1)
    else:
        return count(x * 2024, i-1)


if __name__ == "__main__":
    with open(sys.argv[1], "r") as file:
        input = file.readline().rstrip("\n")
    nums = [ int(e) for e in input.split() ]
    #input = "125 17"
    #nums = [int(x) for x in input.strip().split(" ")]
    print(nums)
    print(sum(count(x, 75) for x in nums))
