# Computer Science University Coursework

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)
![Java](https://img.shields.io/badge/Java-17+-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15+-336791?style=flat-square&logo=postgresql&logoColor=white)
![License](https://img.shields.io/badge/Coursework-BSc_Computer_Science-2ea44f?style=flat-square)

A structured archive of laboratory works, algorithmic implementations, object-oriented systems, and relational database engineering assignments completed during my BSc in Computer Science at **Alfred Nobel University** (Dnipro, Ukraine).

---

## Repository Architecture

    cs-university-coursework/
    ├── year-1/
    │   ├── java-oop/
    │   │   ├── battleship-java-engine/    # Console game engine & file-driven fleet config
    │   │   ├── sales-analysis-tool/       # Tabular sales aggregation & reporting
    │   │   └── wine-catalog-system/       # Domain modeling & collection filtering
    │   └── python-basics/
    │       ├── bank-api-tracker/          # REST API client & JSON data parser
    │       └── python-word-games/         # State-driven CLI word-guessing game
    └── year-2/
        ├── algorithms-graphs/
        │   └── route_finder.py            # Batch geocoding & Dijkstra multimodal routing
        ├── databases-postgresql/
        │   ├── taxi_db.sql                # 3NF schema, complex JOINs & PL/pgSQL routines
        │   ├── taxi_db.py                 # Transactional psycopg2 client & DDL/DML runner
        │   └── taxi_joins.py              # Multi-table relational reporting client
        └── oop-python/
            ├── bank_account.py            # Parametric polymorphism (TypeVar, Generic[T])
            └── cat_factory.py             # Custom hashing, equality & CLI state manager

---

## Modules Breakdown

### Year 1 — Core Programming & Object-Oriented Design

| Module | Directory | Technical Focus & Implementation |
| :--- | :--- | :--- |
| **Battleship Engine** | `year-1/java-oop/battleship-java-engine` | Turn-based grid combat engine in Java with external fleet initialization (`fleets.txt`), hit/miss state validation, and boundary checks. |
| **Wine Catalog System** | `year-1/java-oop/wine-catalog-system` | Object-oriented domain modeling demonstrating encapsulation, custom constructors, and collection traversal. |
| **Sales Analysis Tool** | `year-1/java-oop/sales-analysis-tool` | Procedural and object-oriented data aggregation utility for computing summary sales metrics. |
| **Bank API Tracker** | `year-1/python-basics/bank-api-tracker` | HTTP client (`dz_api.py`) for querying external financial/exchange rate APIs, parsing JSON payloads, and formatting output. |
| **Word Guessing Game** | `year-1/python-basics/python-word-games` | Interactive CLI implementation (`pole_chudes.py`) built around string masking, attempt tracking, and loop control. |

### Year 2 (Semester 3) — Algorithms, Type Systems & Databases

| Module | Directory | Technical Focus & Implementation |
| :--- | :--- | :--- |
| **Multimodal Route Finder** | `year-2/algorithms-graphs/route_finder.py` | Batch geocoding of 24 Eurasian cities via Nominatim with `RateLimiter` throttling; constructs an undirected weighted graph (land and sea edges) using WGS-84 geodesic distances (`geopy`) and computes optimal paths via a custom implementation of **Dijkstra's algorithm**. |
| **Relational Taxi DB** | `year-2/databases-postgresql/` | **3NF normalized schema** (6 tables: `clients`, `tariffs`, `drivers`, `cars`, `orders`, `payments`) with referential integrity (`CASCADE` / `SET NULL`). Includes multi-table `INNER`, `LEFT`, `RIGHT`, and `FULL JOIN` queries, `PL/pgSQL` functions/procedures (`calc_order_cost`, `add_order`, `driver_report`, `copy_database`), and a `psycopg2` Python client with explicit transaction management. |
| **Generic Bank Containers** | `year-2/oop-python/bank_account.py` | Static type safety and parametric polymorphism in Python using `typing.Generic[T]` and `TypeVar` to support heterogeneous account identifiers (`int` and `str`). |
| **Cat Factory CLI** | `year-2/oop-python/cat_factory.py` | Value-based equality (`__eq__`), deterministic tuple hashing (`__hash__`), and `collections.defaultdict` indexing within an interactive CRUD state loop. |

---

## Setup & Local Execution

1. **Clone the repository:**

       git clone https://github.com/hn9lth7/cs-university-coursework.git
       cd cs-university-coursework

2. **Install Python dependencies:**

       pip install psycopg2-binary geopy

3. **Configure environment variables & run PostgreSQL modules:**

       $env:DB_PASSWORD="your_postgres_password"
       python year-2/databases-postgresql/taxi_db.py
