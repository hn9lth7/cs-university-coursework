# Wine Catalog System 

![Java](https://img.shields.io/badge/Java-17+-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![Paradigm](https://img.shields.io/badge/Paradigm-OOP_%7C_Encapsulation-2ea44f?style=flat-square)
![API](https://img.shields.io/badge/API-java.time-007396?style=flat-square)

An object-oriented Java domain model demonstrating strict encapsulation, defensive copying of mutable collections, and calendar-accurate aging calculations using the `java.time` API.

---

## Project Structure

| File | Role |
| :--- | :--- |
| `Wine.java` | Encapsulated domain entity storing metadata (`name`, `brand`, `country`, `bottlingDate`) and tasting notes (`List<String>`). |
| `WineCatalogExample.java` | Executable driver instantiating a sample bottle (`Chateau Margaux`, `Cabernet Sauvignon`), attaching tasting notes, and evaluating current age relative to `LocalDate.now()`. |

---

## Design Highlights

* **Defensive Copying:** both `getNotes()` and `setNotes(List<String>)` return or store fresh `new ArrayList<>(...)` instances to guarantee callers cannot mutate internal object state directly.
* **Sanitized Mutation:** `addNote(String)` guards against `null`, empty, and whitespace-only entries by trimming input before insertion.
* **Safe Aging Calculation:** `calculateAging(LocalDate currentDate)` delegates year computation to `Period.between(bottlingDate, currentDate).getYears()`. If either date is `null` or `currentDate` precedes `bottlingDate`, the method safely returns `0`.
* **Formatted Serialization:** provides `getAllNotes()` for multi-line display and overrides `toString()` for structured logging/debugging.

---

## Build & Run

```bash
cd year-1/java-oop/java-atm-simulator/wine-catalog-system
javac Wine.java WineCatalogExample.java
java WineCatalogExample
```
