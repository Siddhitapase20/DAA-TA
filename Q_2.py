import networkx as nx
import matplotlib.pyplot as plt
import random, time, statistics

def cover(g):
    c = set()
    ed = list(g.edges())
    while ed:
        u, v = random.choice(ed)
        pick = u if random.randint(0,1)==0 else v
        c.add(pick)
        left = []
        for e in ed:
            if pick not in e:
                left.append(e)
        ed = left
    return c

def repeat(n, p, t=10):
    sz = []
    tt = []
    g = nx.Graph()
    for i in range(n):
        g.add_node(i)
    for i in range(n-1):
        g.add_edge(i,i+1)
        if random.random()<p:
            j = random.randint(0,n-1)
            g.add_edge(i,j)
    for x in range(t):
        st = time.time()
        c = cover(g)
        en = time.time()
        sz.append(len(c))
        tt.append(en-st)
    a = sum(sz)/t
    v = statistics.variance(sz)
    tm = sum(tt)/t
    return a,v,tm

def main():
    n=100
    p1=[0.01,0.02,0.05]
    t=10
    a1=[]
    v1=[]
    t1=[]
    for p in p1:
        a,v,tm=repeat(n,p,t)
        a1.append(a)
        v1.append(v)
        t1.append(tm)
        print("density:",p)
        print("avg cover =",round(a,2))
        print("var =",round(v,2))
        print("time =",round(tm,4),"sec")
        print()
    plt.plot(p1,a1,'o-',label='avg size')
    plt.plot(p1,v1,'s-',label='variance')
    plt.xlabel('density')
    plt.ylabel('value')
    plt.title('vertex cover result')
    plt.legend()
    plt.grid(True)
    plt.show()

    plt.plot(p1,t1,'o-',color='red')
    plt.xlabel('density')
    plt.ylabel('time (s)')
    plt.title('time vs density')
    plt.grid(True)
    plt.show()

if __name__=='__main__':
    main()
