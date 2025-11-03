import os
import pandas as pd
import networkx as nx
from pyvis.network import Network
import webbrowser

# Get base directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load structured triples
TRIPLETS_PATH = os.path.join(BASE_DIR, "output", "triplets_extracted.csv")
try:
    data = pd.read_csv(TRIPLETS_PATH)
except FileNotFoundError:
    print(f" Triplets file not found at {TRIPLETS_PATH}")
    print("Please run modules/knowledge_extraction.py first")
    exit(1)

# Convert each row into a (subject, predicate, object) triple
triples_list = list(zip(data["Subject"], data["Predicate"], data["Object"]))

print(f" Extracted {len(triples_list)} triples from triplets_extracted.csv")

# Build Knowledge Graph
G = nx.DiGraph()

for subj, rel, obj in triples_list:
    G.add_node(subj, color="lightblue", size=30, font={'size': 20})
    G.add_node(obj, color="lightgreen", size=25)
    G.add_edge(subj, obj, label=rel, width=2, color="#888888")

print(f" Graph built with {len(G.nodes())} nodes and {len(G.edges())} edges.\n")

# Print a few relationships
for node in list(G.nodes())[:5]:
    if len(G[node]) > 0:
        print(f"Relations for '{node}':")
        for neighbor in G[node]:
            print("→", neighbor, "| Relation:", G[node][neighbor]["label"])
        print()

# Customize visualization
net = Network(
    height="800px", 
    width="100%", 
    directed=True, 
    notebook=False,
    bgcolor="#ffffff",
    font_color="#333333"
)
net.from_nx(G)
net.toggle_physics(True)

# Additional customization
net.set_options("""
{
  "physics": {
    "barnesHut": {
      "gravitationalConstant": -80000,
      "springLength": 250
    },
    "minVelocity": 0.75
  },
  "nodes": {
    "borderWidth": 2,
    "borderWidthSelected": 4
  }
}
""")

# Save as interactive HTML
OUTPUT_HTML = os.path.join(BASE_DIR, "output", "my_final_knowledge_graph.html")
net.write_html(OUTPUT_HTML)
print(f" Interactive Knowledge Graph saved as {OUTPUT_HTML}")
webbrowser.open(OUTPUT_HTML)
