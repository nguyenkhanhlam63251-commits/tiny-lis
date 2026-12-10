# Tiny LIS

Entry for the make.fun bounty
[Tiny LIS: Shortest Python Subsequence Solver Wins](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
($2, top 10 smallest passing solutions share the prize; deadline
2026-12-16 00:00 UTC).

`main.py` (Python 3.13, standard library only) reads the test cases from
the single file in `/input/` (`<id>.in`) and writes the longest strictly
increasing subsequence length for each case to `/output/<id>.out`.

Input: line 1 is T (1–50); each case has N (1–50,000) then N signed
32-bit integers. Output: T lines, one LIS length per case.

Algorithm: patience sorting with `bisect_left` — O(N log N) per case,
strictly increasing (equal values never both count).

## Test locally

```sh
mkdir -p /input /output
printf '3\n6\n10 9 2 5 3 7\n5\n7 7 7 7 7\n8\n0 1 0 3 2 3 8 4\n' > /input/sample.in
python3 main.py
cat /output/sample.out   # 3, 1, 5
```

## Submit

Public GitHub repo + 40-character commit SHA + transcript bundle
(see the bounty requirements). The make.fun account behind this entry is
`calm-comet-14-4652`.

Note: this bounty ranks by the compressed size of the whole repository,
so the README and LICENSE cost a little size — but the LICENSE is required
by the bounty, and the README documents the entry.
