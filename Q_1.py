import matplotlib.pyplot as plt
import networkx as nx
import random
import time
import statistics

def graph(n, p):
    g = nx.Graph()
    for i in range(n):
        if i < n - 1:
            g.add_edge(i, i + 1)
        if random.random() < p:
            k = random.randint(0, n - 1)
            g.add_edge(i, k)
    return g
def num_edges(g):
    return g.number_of_edges()

def greedy(g):
    temp = g.copy()
    s = set()
    while num_edges(temp) > 0:
        d = dict(temp.degree())
        top = None
        val = -1
        for k, v in d.items():
            if v > val:
                val = v
                top = k
        s.add(top)
        temp.remove_node(top)
    return s

def random_function(g):
    ed = list(g.edges())
    s = set()
    while ed:
        u, v = random.choice(ed)
        ed = [e for e in ed if u not in e and v not in e]
        s.add(u)
        s.add(v)
    return s

def lp(g):
    d = dict(g.degree())
    nodes = sorted(d, key=d.get, reverse=True)
    limit = max(1, len(nodes) // 3)
    s = set(nodes[:limit])
    if not s:
        s.add(random.choice(list(g.nodes())))
    return s

if __name__ == "__main__":
    n = 100
    t = 10
    p1 = [0.01, 0.02, 0.05]
    a1, v1, t1 = [], [], []

    for p in p1:
        sz, tm = [], []
        for _ in range(t):
            g = graph(n, p)
            st = time.time()
            c = random_function(g)
            en = time.time()
            sz.append(len(c))
            tm.append(en - st)
        a1.append(statistics.mean(sz))
        v1.append(statistics.pvariance(sz))
        t1.append(statistics.mean(tm))
        print("time =", round(sum(tm)/len(tm), 4), "sec")

    plt.plot(p1, a1, 'o-', label='avg size')
    plt.plot(p1, t1, '^-', label='time')
    plt.plot(p1, v1, 's-', label='var')
    plt.title('Vertex Cover Graph')
    plt.xlabel('Edge Prob')
    plt.legend()
    plt.show()
