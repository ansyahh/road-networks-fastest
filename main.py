import os
from heapq import heappop, heappush


def solve():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = list(map(int, f.read().split()))

    pos = 1
    out = []
    push = heappush
    pop = heappop
    for _ in range(data[0]):
        n = data[pos]
        m = data[pos + 1]
        s = data[pos + 2]
        pos += 3
        adj = [[] for _ in range(n)]
        dist = [1 << 62] * n
        heap = []
        for hub in data[pos:pos + s]:
            if dist[hub]:
                dist[hub] = 0
                heap.append(hub)
        pos += s
        end = pos + 3 * m
        while pos < end:
            u = data[pos]
            v = data[pos + 1]
            if u != v:
                adj[u].append((data[pos + 2], v))
            pos += 3
        # Heap entries pack (distance, node) into one int: node < 8192.
        count = 0
        total = 0
        dist_local = dist
        adj_local = adj
        while heap:
            key = pop(heap)
            u = key & 8191
            d = key >> 13
            if d != dist_local[u]:
                continue
            count += 1
            total += d
            for w, v in adj_local[u]:
                nd = d + w
                if nd < dist_local[v]:
                    dist_local[v] = nd
                    push(heap, (nd << 13) | v)
        out.append(f"{count} {total}")

    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write("\n".join(out) + "\n")


solve()
