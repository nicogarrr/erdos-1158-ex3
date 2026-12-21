#!/usr/bin/env python3
"""Independent witness check via C4-free intersections of pair links."""
import argparse
from itertools import combinations
import json
from pathlib import Path


def check(path, n, size):
    obj = json.loads(Path(path).read_text())
    if obj['n'] != n:
        raise ValueError('wrong n')
    edges = set()
    for row in obj['triples']:
        if len(row) != 3 or any(type(i) is not int for i in row):
            raise ValueError(f'not an integer triple: {row}')
        e = tuple(sorted(row))
        if not (1 <= e[0] < e[1] < e[2] <= n) or e in edges:
            raise ValueError(f'invalid or duplicate triple: {row}')
        edges.add(e)
    if len(edges) != size:
        raise ValueError(f'expected {size} triples, found {len(edges)}')
    for a,b in combinations(range(1,n+1), 2):
        vertices = set(range(1,n+1)) - {a,b}
        adj = {v:set() for v in vertices}
        for u,v in combinations(sorted(vertices), 2):
            if all(tuple(sorted((w,u,v))) in edges for w in (a,b)):
                adj[u].add(v)
                adj[v].add(u)
        for u,v in combinations(sorted(vertices),2):
            common = sorted(adj[u] & adj[v])
            if len(common) >= 2:
                raise ValueError(f'forbidden copy on pairs {(a,b)}, {(u,v)}, {tuple(common[:2])}')
    print(f'VERIFIED n={n}, triples={size}, all common-link graphs are C4-free')


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('n',type=int)
    p.add_argument('size',type=int)
    p.add_argument('file')
    a=p.parse_args()
    check(a.file,a.n,a.size)
