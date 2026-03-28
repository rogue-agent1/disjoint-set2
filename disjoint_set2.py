#!/usr/bin/env python3
"""Disjoint Set (Union-Find) with path compression and union by rank — zero-dep."""

class DisjointSet:
    def __init__(self, n):
        self.parent=list(range(n)); self.rank=[0]*n; self.size=[1]*n; self.components=n
    def find(self, x):
        while self.parent[x]!=x:
            self.parent[x]=self.parent[self.parent[x]]  # path halving
            x=self.parent[x]
        return x
    def union(self, x, y):
        rx,ry=self.find(x),self.find(y)
        if rx==ry: return False
        if self.rank[rx]<self.rank[ry]: rx,ry=ry,rx
        self.parent[ry]=rx; self.size[rx]+=self.size[ry]
        if self.rank[rx]==self.rank[ry]: self.rank[rx]+=1
        self.components-=1; return True
    def connected(self, x, y): return self.find(x)==self.find(y)
    def component_size(self, x): return self.size[self.find(x)]

def kruskal(n, edges):
    edges.sort(key=lambda e:e[2]); ds=DisjointSet(n); mst=[]; cost=0
    for u,v,w in edges:
        if ds.union(u,v): mst.append((u,v,w)); cost+=w
    return mst,cost

if __name__=="__main__":
    ds=DisjointSet(10)
    for a,b in [(0,1),(2,3),(4,5),(0,2),(6,7),(4,6),(0,4)]:
        ds.union(a,b)
        print(f"  Union({a},{b}): components={ds.components}")
    print(f"Connected(0,7): {ds.connected(0,7)}")
    print(f"Connected(0,8): {ds.connected(0,8)}")
    # Kruskal's MST
    edges=[(0,1,4),(0,7,8),(1,2,8),(1,7,11),(2,3,7),(2,8,2),(2,5,4),(3,4,9),(3,5,14),(4,5,10),(5,6,2),(6,7,1),(6,8,6),(7,8,7)]
    mst,cost=kruskal(9,edges)
    print(f"\nMST cost: {cost}")
    for u,v,w in mst: print(f"  {u}-{v}: {w}")
