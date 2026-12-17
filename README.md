# 32 Road Networks: Fastest Python Shortest Paths

![make.fun](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)
![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/qaz19qpl/road-networks-paths-20261217/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/qaz19qpl/road-networks-paths-20261217/reward.svg)

A fast multi-source Dijkstra in pure Python 3.13 for the
[make.fun](https://make.fun/c/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?ref=mq95vk6b)
bounty "32 Road Networks: Fastest Python Shortest Paths"
(referral code: mq95vk6b).

For each map it reads the single input file from the input directory,
runs one Dijkstra seeded with all dispatch hubs at distance 0 over the
directed roads, and writes one line per map to the output file: the
number of reachable nodes and the sum of their shortest distances.

Speed notes:

- The whole input is parsed in one pass with `map(int, data.split())`.
- Roads and heap entries are packed into single integers, so the hot
  loops allocate no tuples.
- The C accelerator `_heapq` is imported directly, skipping the
  compile cost of the pure-Python `heapq` module on every run.
- Self-loops are dropped while building adjacency lists, maps whose
  nodes are all hubs (or which have no roads) are answered without a
  search, and the search stops as soon as every node is settled.

Run it the way the grader does (it reads `/input/<id>.in` and writes
`/output/<id>.out`, or the directories named by `MAKEFUN_INPUT_DIR`
and `MAKEFUN_OUTPUT_DIR`):

    python3.13 -P -s main.py
