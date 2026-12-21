#!/usr/bin/env python3
import hashlib, itertools, json, pathlib, sys

def main(path):
    raw = pathlib.Path(path).read_bytes(); payload = json.loads(raw)
    n = payload['n']; assert type(n) is int and n >= 6
    V = set(range(1,n+1)); links = {v:set() for v in V}; seen=set()
    for row in payload['triples']:
        a,b,c=row
        assert all(type(i) is int for i in row) and a<b<c and set(row)<=V
        t=frozenset(row); assert t not in seen; seen.add(t)
        for i in t: links[i].add(t-{i})
    apex_pairs = opposite_pairs = 0
    for u,v in itertools.combinations(sorted(V),2):
        apex_pairs += 1; W=V-{u,v}
        adj={a:set() for a in W}
        for a,b in links[u]&links[v]:
            assert a in W and b in W
            adj[a].add(b);adj[b].add(a)
        for a,b in itertools.combinations(sorted(W),2):
            opposite_pairs += 1
            if len(s:=adj[a]&adj[b])>=2:
                raise SystemExit(f'forbidden: {(u,v)} / {(a,b)} / {sorted(s)[:2]}')
    print(f'Common-link checker: n={n}, edges={len(seen)}, apex_pairs={apex_pairs}, opposite_pairs={opposite_pairs}, sha256={hashlib.sha256(raw).hexdigest()}')
if __name__=='__main__': main(sys.argv[1])
