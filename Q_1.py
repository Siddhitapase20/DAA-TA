
import networkx as nx
import random
import time
import matplotlib.pyplot as plt
from pulp import LpProblem, LpVariable, LpMinimize, lpSum

def make(n, p):
    g = nx.Graph()
    for i in range(n):
        g.add_node(i)
    for i in range(n):
        for j in range(i + 1, n):
            if random.random() < p:
                g.add_edge(i, j)
    return g

def greedy(g):
    s = set()
    e = list(g.edges())
    while e:
        u, v = random.choice(e)
        s.update([u, v])
        e = [x for x in e if u not in x and v not in x]
    return s

def lp(g):
    m = LpProblem("cover", LpMinimize)
    x = {v: LpVariable(f"x{v}", 0, 1) for v in g.nodes()}
    m += lpSum(x[v] for v in g.nodes())
    for (u, v) in g.edges():
        m += x[u] + x[v] >= 1
    m.solve()
    s = {v for v in g.nodes() if x[v].value() >= 0.5}
    return s

def random_fun(g):
    s = set()
    e = list(g.edges())
    while e:
        u, v = random.choice(e)
        pick = random.choice([u, v])
        s.add(pick)
        e = [x for x in e if pick not in x]
    return s

def cover_check(g, s):
    total = len(g.edges())
    c = sum(1 for (u, v) in g.edges() if u in s or v in s)
    if total == 0:
        return 1
    return c / total

def run(n=100, p=0.05):
    g = make(n, p)
    print("Graph:", n, "nodes,", len(g.edges()), "edges")

    t1 = time.time()
    a = greedy(g)
    t1 = time.time() - t1

    t2 = time.time()
    b = lp(g)
    t2 = time.time() - t2

    t3 = time.time()
    c = random_fun(g)
    t3 = time.time() - t3

    print("\n--- Result ---")
    print("Method     Size    Time(s)   Cover(%)")
    print("------------------------------------")
    print("Greedy   ", len(a), "   ", round(t1, 4), "   ", round(cover_check(g, a)*100, 2))
    print("LP       ", len(b), "   ", round(t2, 4), "   ", round(cover_check(g, b)*100, 2))
    print("Random   ", len(c), "   ", round(t3, 4), "   ", round(cover_check(g, c)*100, 2))

    nx.draw(g, with_labels=True, node_color="skyblue", edge_color="gray")
    plt.title("IoT Sensor Network Graph")
    plt.show()

if __name__ == "__main__":
    run(100, 0.05)
