# Retail Sales Analysis Tool 

![Java](https://img.shields.io/badge/Java-17+-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![Topic](https://img.shields.io/badge/Topic-KPI_Aggregation-0052CC?style=flat-square)
![Data](https://img.shields.io/badge/Data_Structures-Primitive_Arrays-2ea44f?style=flat-square)

A lightweight Java command-line analytics utility (`Main.java`, class `SalesAnalysis`) that simulates a 21-day retail sales ledger, aggregates performance across weekly intervals, and generates rule-based operational recommendations.

---

## Processing Pipeline

1. **Synthetic Ledger Generation:** populates a 21-element primitive array (`int[] s`) with daily revenue values drawn uniformly from `[100, 250]` using `java.util.Random`.
2. **Single-Pass Metric Aggregation:** within a single $O(N)$ loop, computes:
   * cumulative 3-week revenue (`sum`);
   * weekly bucket totals (`w[i / 7]`);
   * peak daily revenue (`max`) and its corresponding day/week index (`maxI`).
3. **Statistical Evaluation:** computes the floating-point daily mean (`sum / 21.0`) and performs a second linear pass to count underperforming days falling strictly below the mean (`below`).
4. **Best-Week Selection & Recommendation:** identifies the highest-performing week across `w[0..2]` and compares it against the expected weekly baseline (`avg * 7`) to emit an actionable strategy message.

---

## Sample Output

```text
Загалом: 3642
Середнє: 173.42857142857142
Нижче середнього: 10
Максимум: 248 (тиждень 2)
Кращий тиждень: 2
Рекомендація: Зберігати поточну стратегію.
```

---

## Build & Run

```bash
cd year-1/java-oop/java-atm-simulator/sales-analysis-tool
javac Main.java
java SalesAnalysis
```
