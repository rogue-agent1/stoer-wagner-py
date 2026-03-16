#!/usr/bin/env python3
"""Stoer-Wagner — global minimum cut in undirected weighted graph."""

def stoer_wagner(n, edges):
    adj = [[0]*n for _ in range(n)]
    for u, v, w in edges: adj[u][v] += w; adj[v][u] += w
    merged = list(range(n)); best_cut = float('inf'); best_part = None
    nodes = list(range(n))
    for _ in range(n-1):
        w = [0]*n; order = []
        in_A = [False]*n
        for i in range(len(nodes)):
            # Pick max weight node not in A
            best = -1
            for u in nodes:
                if not in_A[u] and (best == -1 or w[u] > w[best]): best = u
            in_A[best] = True; order.append(best)
            for v in nodes:
                if not in_A[v]: w[v] += adj[best][v]
        t = order[-1]; s = order[-2]
        if w[t] < best_cut:
            best_cut = w[t]
            best_part = {u for u in range(n) if merged[u] == merged[t] or merged[u] == t}
        # Merge s and t
        for v in nodes:
            if v != t: adj[s][v] += adj[t][v]; adj[v][s] += adj[v][t]
        nodes.remove(t)
        for i in range(n):
            if merged[i] == t: merged[i] = s
    return best_cut

def main():
    edges = [(0,1,2),(0,4,3),(1,2,3),(1,4,2),(1,5,2),(2,3,4),(2,6,2),(3,6,2),(3,7,2),(4,5,3),(5,6,1),(6,7,3)]
    print(f"Min cut: {stoer_wagner(8, edges)}")

if __name__ == "__main__": main()
