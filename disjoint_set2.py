#!/usr/bin/env python3
"""disjoint_set2 - Union-Find with path compression and union by rank."""
import sys
class UnionFind:
    def __init__(self, n):
        self.parent=list(range(n)); self.rank=[0]*n; self.size=[1]*n; self.components=n
    def find(self, x):
        while self.parent[x]!=x: self.parent[x]=self.parent[self.parent[x]]; x=self.parent[x]
        return x
    def union(self, x, y):
        px, py=self.find(x), self.find(y)
        if px==py: return False
        if self.rank[px]<self.rank[py]: px, py=py, px
        self.parent[py]=px; self.size[px]+=self.size[py]
        if self.rank[px]==self.rank[py]: self.rank[px]+=1
        self.components-=1; return True
    def connected(self, x, y): return self.find(x)==self.find(y)
    def component_size(self, x): return self.size[self.find(x)]
if __name__=="__main__":
    n=int(sys.argv[1]) if len(sys.argv)>1 else 10
    uf=UnionFind(n)
    import random
    edges=[(random.randint(0,n-1), random.randint(0,n-1)) for _ in range(n)]
    for u,v in edges:
        merged=uf.union(u,v)
        if merged: print(f"Union({u},{v}) → merged")
    print(f"Components: {uf.components}")
    for i in range(n): print(f"  {i} → group {uf.find(i)} (size {uf.component_size(i)})")
