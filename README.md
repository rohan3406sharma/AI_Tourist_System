# AI-Based Intelligent Tourist Recommendation System

An undergraduate Artificial Intelligence course project demonstrating classical AI concepts:

- **Rule-Based Expert System** — IF-THEN production rules
- **Knowledge Representation** — SQLite + JSON knowledge base
- **Heuristic Scoring** — Weighted multi-factor evaluation function
- **Graph Search** — Nearest-neighbour route optimisation on city graph

---

## Prerequisites

- Python 3.10+
- pip

---

## Installation & Running

```bash
# 1. Enter project folder
cd ai_tourist_system

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the application
python main.py
```

Then open your browser at: **http://127.0.0.1:5000**

---

## Project Structure

```
ai_tourist_system/
├── main.py                      # App entry point
├── config.py                    # Configuration & AI weights
├── requirements.txt
│
├── app/
│   ├── input_parser.py          # Parses & validates user input
│   ├── preference_analyzer.py   # Derives AI constraints
│   ├── recommendation_engine.py # Orchestrates the full AI pipeline
│   └── ai_engine/
│       ├── rule_engine.py       # IF-THEN rule-based expert system
│       ├── scoring_model.py     # Heuristic scoring formula
│       └── route_planner.py     # Graph search route optimisation
│
├── api/
│   └── routes.py                # Flask HTTP endpoints
│
├── database/
│   ├── db.py                    # DB connection, seeding, queries
│   └── models.py                # SQL schema
│
├── data/
│   ├── tourist_places.json      # Tourist knowledge base (20 places)
│   └── city_graph.json          # City graph (nodes + weighted edges)
│
├── templates/
│   ├── index.html               # Search / input page
│   └── results.html             # AI results + itinerary page
│
└── utils/
    └── helpers.py               # Shared utility functions
```

---

## AI Concepts Explained

### 1. Rule-Based Expert System (`rule_engine.py`)
Classic production rules filter the knowledge base:
```
IF interest == 'history'   THEN keep categories: [history]
IF interest == 'nature'    THEN keep categories: [nature]
IF interest == 'adventure' THEN keep categories: [adventure, nature]
IF budget == 'low'         THEN remove places with cost > ₹100
IF rating < 3.5            THEN discard place
```

### 2. Heuristic Scoring (`scoring_model.py`)
```
Score(place) = W_interest × interest_match
             + W_rating   × rating
             + W_distance × distance_from_centre_km
```
Weights are configurable in `config.py`.

### 3. Graph Search (`route_planner.py`)
- Builds a weighted undirected graph from `city_graph.json` using **NetworkX**
- Uses **Dijkstra** (via NetworkX) to compute shortest paths between places
- Applies a **nearest-neighbour greedy heuristic** (O(n²) TSP approximation) to find the optimal visiting order

### 4. Knowledge Representation
- Tourist places stored in SQLite (structured relational data)
- City road graph stored in JSON (nodes + weighted edges)

---

## API Endpoints

| Method | Endpoint      | Description                  |
|--------|---------------|------------------------------|
| GET    | `/`           | Main search page             |
| POST   | `/recommend`  | Generate AI recommendations  |
| GET    | `/api/cities` | List available cities        |
| GET    | `/health`     | System health check          |

---

## Sample Input / Output

**Input:**
- City: Pune
- Interests: Nature
- Budget: Low
- Days: 2

**Output:**
```
Day 1: Rajiv Gandhi Zoo, Empress Botanical Garden, Pashan Lake
Day 2: Vetal Hill, Khadakwasla Dam, Mulshi Lake
```
