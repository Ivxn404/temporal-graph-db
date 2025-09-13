import time, sys, random
import networkx as nx
import matplotlib.pyplot as plt

class TemporalGraph:
    def __init__(self):
        self.nodes = {}  # node_id: [(t_start, t_end), ...]
        self.edges = {}  # (a,b):  [(t_start, t_end), ...]

    def add_node(self, node, t):
        self.nodes.setdefault(node, []).append( (t, float('inf')) )
    def remove_node(self, node, t):
        for idx, (a,b) in enumerate(self.nodes[node]):
            if b == float('inf'): self.nodes[node][idx] = (a, t)
    def add_edge(self, a, b, t):
        self.edges.setdefault((a,b), []).append( (t, float('inf')) )
    def remove_edge(self, a, b, t):
        for idx, (aa,bb) in enumerate(self.edges[(a,b)]):
            if bb == float('inf'): self.edges[(a,b)][idx] = (aa, t)
    def nodes_at(self, t):
        return [n for n,ts in self.nodes.items() for a,b in ts if a<=t<b]
    def edges_at(self, t):
        return [(a,b) for (a,b),ts in self.edges.items() for x,y in ts if x<=t<y]
    def neighbor_at(self, node, t):
        out = []
        for (a,b),ts in self.edges.items():
            for s,e in ts:
                if s<=t<e and a==node: out.append(b)
                if s<=t<e and b==node: out.append(a)
        return out

    def print_snapshot(self, t):
        print(f"\n== Graph at t={t} ==")
        ns, es = self.nodes_at(t), self.edges_at(t)
        print("Nodes:", ns)
        print("Edges:", es)
        for n in ns:
            print(f"  Node {n}: neighbors: {self.neighbor_at(n, t)}")
        self.visualize_snapshot(t, ns, es)

    def visualize_snapshot(self, t, ns, es):
        G = nx.Graph()
        G.add_nodes_from(ns)
        G.add_edges_from(es)
        plt.figure(figsize=(5,3.5))
        pos = nx.spring_layout(G, seed=17)  # fixed layout for temporal consistency
        nx.draw_networkx(G, pos, node_color="#85e1ff", edge_color="#ffd278", with_labels=True)
        plt.title(f"Temporal Graph at t={t}")
        plt.axis('off')
        plt.tight_layout()
        plt.show(block=False)
        plt.pause(0.9)
        plt.close()

    def diff(self, t1, t2):
        n1, n2 = set(self.nodes_at(t1)), set(self.nodes_at(t2))
        e1, e2 = set(self.edges_at(t1)), set(self.edges_at(t2))
        print(f"Nodes added: {n2-n1}   Nodes removed: {n1-n2}")
        print(f"Edges added: {e2-e1}   Edges removed: {e1-e2}")

def main_temporal():
    G = TemporalGraph()
    for t in range(1, 7):
        G.add_node(str(t), t)
        if t>1:
            G.add_edge(str(t-1), str(t), t)
        if t==4: G.remove_node('2', t)
        if t==5: G.remove_edge('3','4', t)
        G.print_snapshot(t)
        time.sleep(0.3)
    print("Snapshot difference between t=3 and t=6:")
    G.diff(3, 6)

if __name__ == "__main__":
    main_temporal()
