#!/usr/bin/env python3
import hashlib, itertools, json, pathlib, sys

def matches(seq):
    if not seq:
        yield ()
    else:
        for j in range(1, len(seq)):
            for t in matches(seq[1:j] + seq[j+1:]):
                yield ((seq[0], seq[j]), *t)

def main(path):
    raw = pathlib.Path(path).read_bytes()
    doc = json.loads(raw)
    n, triples = doc['n'], doc['triples']
    V = range(1,n+1)
    assert all(isinstance(t,list) and len(t)==3 and all(type(i) is int and i in V for i in t) and t[0]<t[1]<t[2] for t in triples)
    E = set(map(tuple,triples)); assert len(E)==len(triples)
    checked = 0
    for W in itertools.combinations(V,6):
        for mp in matches(W):
            checked += 1
            if all(tuple(sorted(t)) in E for t in itertools.product(*mp)):
                raise SystemExit(f'forbidden partition: {mp}')
    print(f'Matching checker: n={n}, edges={len(E)}, partitions={checked}, sha256={hashlib.sha256(raw).hexdigest()}')
if __name__=='__main__': main(sys.argv[1])
