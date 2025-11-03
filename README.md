# Mini Knowledge Graph Project

This project extracts entities and relationships from text to build a knowledge graph.

## Project Structure
- `data/`: Contains raw and processed datasets
- `modules/`: Knowledge extraction code
- `ui/`: Visualization interface
- `output/`: Generated outputs
- `report/`: Milestone reports

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Place dataset in `data/` directory
3. Run extraction: `python modules/knowledge_extraction.py`
4. Visualize graph: `python ui/graph_visualization.py`

## Execution
```bash
# Install dependencies
pip install -r requirements.txt

# Run knowledge extraction
python3 modules/knowledge_extraction.py

# Visualize the knowledge graph
python3 ui/graph_visualization.py
```

The interactive knowledge graph will open in your default browser.

## Dependencies
- pandas
- spacy
- networkx
- pyvis

## Learnings
- Entity and relationship extraction
- Knowledge graph construction
- Interactive visualization techniques
