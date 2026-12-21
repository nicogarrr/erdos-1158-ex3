#!/usr/bin/env python3
"""DIMACS and literal-definition witness checker for the finite K(2,2,2) problem."""
import argparse
import itertools as it
import json
from pathlib import Path


def matchings(v):
    if not v:
        yield ()
    else:
        for i in range(1, len(v)):
            for rest in matchings(v[1:i]+v[i+1:]):
                yield ((v[0],v[i]),)+rest


def forbidden(n):
    for v in it.combinations(range(1,n+1),6):
        for pairs in matchings(v):
            yield tuple(sorted(tuple(sorted(t)) for t in it.product(*pairs)))


def triples(n):
    return tuple(it.combinations(range(1,n+1),3))


def validate(path, n, size=None):
    d=json.loads(Path(path).read_text())
    if d['n'] != n:
        raise ValueError('wrong n')
    rows=d['triples']
    edges=set()
    for row in rows:
        if len(row)!=3 or any(type(i)!=int for i in row):
            raise ValueError('not an integer triple')
        edge=tuple(sorted(row))
        if not 1 <= edge[0] < edge[1] < edge[2] <= n or edge in edges:
            raise ValueError(f'invalid or duplicate triple: {row}')
        edges.add(edge)
    if size is not None and len(edges)!=size:
        raise ValueError(f'expected {size} distinct triples, got {len(edges)}')
    copies=[block for block in forbidden(n) if all(t in edges for t in block)]
    if copies:
        raise ValueError(f'{len(copies)} forbidden copies, first is {copies[0]}')
    return len(edges)


class CNF:
    def __init__(self,n):
        self.nv=n
        self.cl=[]

    def var(self):
        self.nv+=1
        return self.nv

    def add(self,*c):
        self.cl.append(c)

    def at_most(self,lits,k):
        # Forward sequential counter. A[i,j] means at least j among the
        # first i inputs; propagation forces the threshold when it is met.
        # Conversely its semantic assignment extends every valid input.
        if k<0:
            self.add()
            return
        if k>=len(lits):
            return
        prev={}
        for i,x in enumerate(lits,1):
            cur={j:self.var() for j in range(1,min(k,i)+1)} if i<len(lits) else {}
            for j,a in cur.items():
                if j in prev:
                    self.add(-prev[j],a)
                if j==1:
                    self.add(-x,a)
                elif j-1 in prev:
                    self.add(-x,-prev[j-1],a)
            if k==0:
                self.add(-x)
            elif k in prev:
                self.add(-x,-prev[k])
            prev=cur

    def at_least(self,lits,k):
        self.at_most([-i for i in lits], len(lits)-k)

    def lex_le(self,A,B):
        # Lex-leader: only enforce comparisons while the prefix is equal.
        prev=None
        unequal=[(a,b) for a,b in zip(A,B,strict=True) if a!=b]
        for i,(a,b) in enumerate(unequal):
            guard=[] if prev is None else [-prev]
            self.add(*guard,-a,b)
            if i+1<len(unequal):
                q=self.var()
                self.add(*guard,-a,-b,q)
                self.add(*guard,a,b,q)
                prev=q

    def save(self,path):
        data=[f'p cnf {self.nv} {len(self.cl)}\n']
        data.extend(' '.join(map(str,c))+' 0\n' for c in self.cl)
        Path(path).write_text(''.join(data))


def core(n):
    ts=triples(n)
    x={e:i for i,e in enumerate(ts,1)}
    f=CNF(len(ts))
    for block in forbidden(n):
        f.add(*(-x[t] for t in block))
    return f,x


def build(n, k, lex=False, degree=False, max_deletion=None):
    f,x=core(n)
    f.at_least(list(x.values()),k)
    if degree:
        # Exact size without loss by taking a k-edge subfamily, and label
        # a vertex of minimum degree as n. Lex-breaking, if requested, leaves n fixed.
        f.at_most(list(x.values()),k)
        f.at_most([a for t,a in x.items() if n in t],3*k//n)
        if max_deletion is not None:
            for v in range(1,n+1):
                f.at_least([a for t,a in x.items() if v in t],k-max_deletion)
    if lex:
        for a,b in it.combinations(range(1,n+1-int(degree)),2):
            perm=lambda v: b if v==a else a if v==b else v
            f.lex_le(list(x.values()),[x[tuple(sorted(map(perm,t)))] for t in x])
    return f


def main():
    p=argparse.ArgumentParser()
    subs=p.add_subparsers(dest='command',required=True)
    s=subs.add_parser('cnf')
    s.add_argument('n',type=int)
    s.add_argument('k',type=int)
    s.add_argument('output')
    s.add_argument('--lex',action='store_true')
    s.add_argument('--degree',action='store_true')
    s.add_argument('--max-deletion',type=int)
    s=subs.add_parser('check')
    s.add_argument('n',type=int)
    s.add_argument('size',type=int)
    s.add_argument('file')
    s=subs.add_parser('blocks')
    s.add_argument('n',type=int)
    a=p.parse_args()
    if a.command=='cnf':
        f=build(a.n,a.k,a.lex,a.degree,a.max_deletion)
        f.save(a.output)
        print(f'{f.nv} variables / {len(f.cl)} clauses')
    elif a.command=='check':
        k=validate(a.file,a.n,a.size)
        print(f'VERIFIED n={a.n}, triples={k}, forbidden copies=0')
    else:
        x={t:i for i,t in enumerate(triples(a.n),1)}
        for row in forbidden(a.n):
            print(*map(x.get,row))

if __name__=='__main__':
    main()
