"""Minimum Spanning Tree solver for make.fun's MST Blitz bounty.

Reads one graph from /input/<id>.in, writes the MST total weight (or -1
when disconnected) to /output/<id>.out. Pure Python 3.13 stdlib.

Algorithm: Kruskal with iterative union-find (path halving + union by
size). Input is parsed in bulk with bytes.split() + map(int, ...). Each
edge is packed into one integer, (w << 34) | (u << 17) | v (vertices are
< 2**17), so the sort runs on plain ints instead of tuples, and the
union-find loop is inlined with locals bound for speed.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def main():
    names = os.listdir(INPUT_DIR)
    in_name = names[0]
    with open(INPUT_DIR + "/" + in_name, "rb") as f:
        data = f.read()
    out_name = in_name[:-3] + ".out" if in_name.endswith(".in") else in_name + ".out"

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        ans = 0
    elif m < n - 1:
        # Too few edges to connect n vertices.
        ans = -1
    else:
        keys = sorted([(ww << 34) | (uu << 17) | vv
                       for ww, uu, vv in zip(nums[4::3], nums[2::3], nums[3::3])])
        par = list(range(n))
        sz = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for k in keys:
            w = k >> 34
            a = (k >> 17) & 131071
            b = k & 131071
            ra = a
            while par[ra] != ra:
                par[ra] = par[par[ra]]
                ra = par[ra]
            rb = b
            while par[rb] != rb:
                par[rb] = par[par[rb]]
                rb = par[rb]
            if ra != rb:
                if sz[ra] < sz[rb]:
                    ra, rb = rb, ra
                par[rb] = ra
                sz[ra] += sz[rb]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1

    with open(OUTPUT_DIR + "/" + out_name, "w") as f:
        f.write(str(ans))
        f.write("\n")


main()
