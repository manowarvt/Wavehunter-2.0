
import numpy as np, networkx as nx

def corr_knn_graph(returns_matrix, k=8, min_corr=0.2):
    # returns_matrix: symbols x time
    n = returns_matrix.shape[0]
    G = nx.Graph()
    G.add_nodes_from(range(n))
    corr = np.corrcoef(returns_matrix)
    for i in range(n):
        idx = np.argsort(-corr[i])  # descending
        added = 0
        for j in idx[1:]:  # skip self
            if corr[i,j] >= min_corr:
                G.add_edge(i,j, weight=float(corr[i,j]))
                added += 1
                if added >= k: break
    return G
