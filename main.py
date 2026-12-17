from os import environ, listdir
from _heapq import heappop as pop, heappush as push
from itertools import islice
from collections import deque

INF = 10 ** 18


def solve(pop=pop, push=push, islice=islice, deque=deque):
    in_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = listdir(in_dir)[0]
    with open(in_dir + "/" + name, "rb") as f:
        nums = list(map(int, f.read().split()))

    # One iterator walks the parsed ints map by map; islice hands each
    # map exactly its own numbers without copying slices of the list.
    it = iter(nums)
    lines = []
    for _ in range(next(it)):
        n, m, s = next(it), next(it), next(it)
        if s == n:
            # Every node is a hub: all distances are 0, roads irrelevant.
            deque(islice(it, s + 3 * m), maxlen=0)
            lines.append(f"{n} 0")
            continue
        hubs = list(islice(it, s))
        if m == 0:
            lines.append(f"{s} 0")
            continue

        # Roads packed as single ints (v << 20 | w; w <= 1,000,000 < 2**20)
        # so the build and search loops allocate no tuples. Self-loops can
        # never shorten a distance and are dropped here.
        adj = [[] for _ in range(n)]
        eit = islice(it, 3 * m)
        if m > 2 * n * n:
            # Dense map: far more roads than node pairs, so most roads are
            # parallel. Keep only the shortest road of each ordered pair;
            # the search then scans at most n*n roads instead of m.
            best = {}
            for u, v, w in zip(eit, eit, eit):
                if u != v:
                    k = u << 13 | v
                    old = best.get(k)
                    if old is None or w < old:
                        best[k] = w
            for k, w in best.items():
                adj[k >> 13].append((k & 8191) << 20 | w)
        else:
            for u, v, w in zip(eit, eit, eit):
                if u != v:
                    adj[u].append(v << 20 | w)

        # One Dijkstra seeded with every hub at distance 0. Heap entries
        # are packed ints too (distance << 13 | node; node < 8192), and an
        # entry whose distance no longer matches dist[] is stale.
        dist = [INF] * n
        heap = []
        for h in hubs:
            dist[h] = 0
            push(heap, h)

        count = 0
        total = 0
        while heap:
            key = pop(heap)
            d = key >> 13
            u = key & 8191
            if d != dist[u]:
                continue
            count += 1
            total += d
            if count == n:
                break
            for e in adj[u]:
                nd = d + (e & 1048575)
                v = e >> 20
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, nd << 13 | v)
        lines.append(f"{count} {total}")

    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(out_dir + "/" + out_name, "wb") as f:
        f.write(("\n".join(lines) + "\n").encode())


solve()
