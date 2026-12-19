# Multimodal Route Finder & Dijkstra Solver 

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)
![Library](https://img.shields.io/badge/Geospatial-geopy_%7C_Nominatim-0052CC?style=flat-square)
![Algorithm](https://img.shields.io/badge/Algorithm-Dijkstra-6f42c1?style=flat-square)

A geospatial graph-routing utility (`route_finder.py`) that geocodes 24 Eurasian cities via OpenStreetMap **Nominatim**, builds an undirected weighted multimodal transport graph combining **land corridors** and **sea links**, and computes the globally optimal shortest path from **Vienna** to **Colombo** using a custom implementation of **Dijkstra's algorithm**.

---

## Architecture & Pipeline

1. **Domain Model (`City`):**
   * Encapsulates city name, latitude, and longitude behind private attributes (`__city_name`, `__lat`, `__lon`) exposed via `@property` getters/setters and formatted with `__repr__`.
2. **Throttled Batch Geocoding (`get_city_coordinates`):**
   * Resolves city coordinates via `Nominatim(user_agent="my_batch_geocoder")` wrapped in `geopy.extra.rate_limiter.RateLimiter(min_delay_seconds=1)` to comply with OpenStreetMap API rate limits.
   * Validates every lookup result and aborts cleanly if any coordinate cannot be resolved.
3. **Geodesic Graph Construction (`calculate_road_distances`):**
   * Builds an undirected adjacency list weighted by exact **WGS-84 geodesic distances** (`geopy.distance.geodesic(...).kilometers`), rounded to 2 decimal places.
   * Merges deduplicated land segments extracted from candidate routes with explicit maritime edges:
     * `Istanbul ↔ Mumbai` (sea)
     * `Nagapattinam ↔ Kankesanthurai` (sea)
4. **Shortest-Path Optimization (`dijkstra`):**
   * Implements Dijkstra's algorithm maintaining `distances`, `previous`, and `visited` structures with early stopping upon reaching the target node (`current_city == finish`).
   * Reconstructs the optimal city sequence by backtracking `previous` pointers from destination to origin.
5. **Route Benchmarking:**
   * Evaluates and compares total distances across three predefined candidate corridors (`get_path_distance`) against the shortest path discovered by Dijkstra.

---

## Setup & Run

**Prerequisites:** Python 3.11+, active internet connection (for Nominatim geocoding), and `geopy`.

```bash
pip install geopy
python year-2/algorithms-graphs/route_finder.py
```
