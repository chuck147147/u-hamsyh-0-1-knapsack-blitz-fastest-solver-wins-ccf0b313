"""0/1 Knapsack Blitz: exact solver, fastest per case.

Reads the batch from /input/<id>.in, writes one answer per case to
/output/<id>.out.  Standard library only, Python 3.13.

Per case the cheapest exact method is picked:
  * every usable item fits            -> sum of values
  * n * W small                        -> DP over capacities
  * n * total value small              -> DP over values (min weight)
  * n <= 30                            -> meet in the middle
  * otherwise (should not happen: every case meets one of the four
    bounds)                            -> Pareto-frontier DP fallback
"""

import os
from bisect import bisect_right

CAP = 2000000  # bound from the rules: n * W or n * total value <= this

# Loop form for the capacity DP, picked by measurement on CPython 3.13
# (n * W ~= 2,000,000, the bound): the explicit reverse loop wins while
# W <= ~384 (1.05x at W=320, 1.19x at W=64, 1.64x at W=8) and the
# comprehension wins above ~448 (0.94x-0.95x). Threshold 320 sits on the
# loop side with margin; at W <= 320 the comprehension's per-item slice
# copies and list allocations cost more than the Python-level loop.
LOOP_W_MAX = 320


def dp_capacity(items, W):
    dp = [0] * (W + 1)
    if W <= LOOP_W_MAX:
        for w, v in items:
            for c in range(W, w - 1, -1):
                nv = dp[c - w] + v
                if nv > dp[c]:
                    dp[c] = nv
    else:
        for w, v in items:
            # new list from the old dp: 0/1 semantics, comprehension runs
            # at C speed for the loop itself.
            dp[w:] = [a if a >= b + v else b + v
                      for a, b in zip(dp[w:], dp)]
    return dp[W]


def dp_value(items, W, tot_v):
    INF = 1 << 62
    dp = [INF] * (tot_v + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = [a if a <= b + w else b + w
                  for a, b in zip(dp[v:], dp)]
    for s in range(tot_v, -1, -1):
        if dp[s] <= W:
            return s
    return 0


def _subsets(part, W):
    subs = [(0, 0)]
    for w, v in part:
        subs += [(sw + w, sv + v) for sw, sv in subs if sw + w <= W]
    return subs


def meet_in_middle(items, W):
    n = len(items)
    half = n // 2
    right = _subsets(items[half:], W)
    right.sort()
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    ans = 0
    for w, v in _subsets(items[:half], W):
        i = bisect_right(rw, W - w) - 1
        if i >= 0:
            t = v + rv[i]
            if t > ans:
                ans = t
    return ans


def frontier(items, W):
    fr = [(0, 0)]
    for w, v in items:
        cand = [(a + w, b + v) for a, b in fr if a + w <= W]
        merged = sorted(fr + cand)
        new = []
        best = -1
        for a, b in merged:
            if b > best:
                best = b
                new.append((a, b))
        fr = new
    return fr[-1][1]


def solve_case(items, W):
    n = len(items)
    if n == 0 or W == 0:
        return 0
    tot_w = 0
    tot_v = 0
    for w, v in items:
        tot_w += w
        tot_v += v
    if tot_w <= W:
        return tot_v
    nw = n * W
    nv = n * tot_v
    cap_cost = nw if nw <= CAP else None
    val_cost = nv if nv <= CAP else None
    mitm_cost = (1 << (n // 2 + 3)) if n <= 30 else None
    best = None
    which = None
    for cost, tag in ((cap_cost, 0), (val_cost, 1), (mitm_cost, 2)):
        if cost is not None and (best is None or cost < best):
            best = cost
            which = tag
    if which == 0:
        return dp_capacity(items, W)
    if which == 1:
        return dp_value(items, W, tot_v)
    if which == 2:
        return meet_in_middle(items, W)
    return frontier(items, W)


def main():
    names = sorted(os.listdir('/input'))
    in_path = os.path.join('/input', names[0])
    with open(in_path, 'rb') as f:
        data = f.read()
    nums = list(map(int, data.split()))
    p = 0
    t = nums[p]
    p += 1
    out = []
    for _ in range(t):
        n = nums[p]
        W = nums[p + 1]
        p += 2
        items = []
        for _ in range(n):
            w = nums[p]
            v = nums[p + 1]
            p += 2
            if w <= W and v > 0:
                items.append((w, v))
        out.append(str(solve_case(items, W)))
    os.makedirs('/output', exist_ok=True)
    stem = os.path.splitext(names[0])[0]
    with open(os.path.join('/output', stem + '.out'), 'w') as f:
        f.write('\n'.join(out))
        f.write('\n')


if __name__ == '__main__':
    main()
