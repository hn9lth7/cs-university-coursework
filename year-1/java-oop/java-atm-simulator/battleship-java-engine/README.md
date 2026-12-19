# Multiplayer Battleship Engine 

![Java](https://img.shields.io/badge/Java-17+-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![Algorithm](https://img.shields.io/badge/Algorithm-BFS-6f42c1?style=flat-square)
![Interface](https://img.shields.io/badge/Interface-CLI-2ea44f?style=flat-square)
![Multiplayer](https://img.shields.io/badge/Mode-Turn--Based_Multiplayer-0052CC?style=flat-square)

A terminal-based multiplayer Battleship game engine written in Java (`BattleshipGame.java`). Unlike fixed-grid two-player implementations, this engine dynamically loads arbitrary board dimensions and fleet layouts from external configuration files and uses **Breadth-First Search (BFS)** to discover connected multi-cell ships at runtime.

---

## Core Architecture

* **`Fleet` Blueprint Class:** parses and stores immutable grid dimensions (`rows`, `cols`) and initial ship placements (`char[][] orig`) loaded from `fleets.txt`.
* **`Player` State Class:** maintains an independent mutable copy of the grid (`char[][] grid`), cumulative score (`score`), and elimination status (`eliminated`).
* **BFS Ship Discovery (`getShipCells`):** given any hit coordinate `(r, c)` on a ship segment (`'A'`–`'Z'`), executes a 4-directional BFS (`dr = {-1, 1, 0, 0}`, `dc = {0, 0, -1, 1}`) using a `Queue<int[]>` and a `boolean[][] visited` matrix to collect all contiguous cells belonging to that vessel.
* **Turn Rotation & Win Condition:** cycles turns across active players via `nextIdx(players, cur)`, skipping eliminated participants, and terminates automatically when `alive(players) == 1`.

---

## Scoring & Validation Rules

| Event | Outcome | Score Impact |
| :--- | :--- | :--- |
| **Hit on active ship** | Entire connected ship marked destroyed (`*`) | `+ shipSize * 100` |
| **Repeated hit (`*`)** | Redundant strike penalty | `- shipSize * 30` |
| **Miss (`.`)** | No ship damaged | `0` |
| **Self-targeting** | Command rejected (`Self-inflicted shoot`) | Turn preserved |
| **Unknown / eliminated target** | Command rejected | Turn preserved |
| **Out-of-bounds coordinates** | Command rejected (`Invalid shoot`) | Turn preserved |

---

## Configuration Format (`fleets.txt`)

Each fleet block starts with `<rows> <cols>` followed by `<rows>` ASCII lines where uppercase letters identify distinct ships and `.` represents open water:

```text
2 8
RRRGG.R.
......R.
2 8
DU...TTT
DU......
```

---

## Build & Run

> **Note:** the public class inside `BattleshipGame.java` is named `Battleship`. Ensure the filename matches the class name when compiling directly with `javac` (or run via Java's single-file launcher).

```bash
cd year-1/java-oop/java-atm-simulator/battleship-java-engine
# Option 1: rename file to Battleship.java and compile
javac Battleship.java
java Battleship

# Option 2: run directly with JDK 11+
java BattleshipGame.java
```
