# ATM Simulator 

![Java](https://img.shields.io/badge/Java-17+-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![UI](https://img.shields.io/badge/GUI-Java_Swing-007396?style=flat-square)
![Algorithm](https://img.shields.io/badge/Algorithm-Greedy_Dispensing-2ea44f?style=flat-square)
![Architecture](https://img.shields.io/badge/Pattern-Event--Driven_Desktop-6f42c1?style=flat-square)

A desktop ATM cash-dispensing simulator implemented with **Java Swing** (`ATMSimulator.java`). The application models an automated teller vault with finite banknote inventory across standard UAH denominations, combining an event-driven graphical interface with atomic transactional dispensing logic.

---

## System Overview

The simulator replicates the core operational loop of a physical ATM cash dispenser:

1. **Initialization:** seeds the internal vault (`HashMap<Integer, Integer>`) with 10 banknotes for each supported denomination (`200`, `100`, `50`, `20`, `10` UAH), yielding an initial balance of `3,800 UAH`.
2. **Input Parsing & Validation:** reads user requests from the Swing `JTextField`, trims whitespace, and rejects non-numeric strings, zero/negative values, and requests exceeding the aggregate vault balance.
3. **Greedy Dispensing Calculation:** sorts available denominations in descending order (`TreeMap` with `Collections.reverseOrder()`) and greedily allocates the maximum feasible count of the largest bills first to minimize total banknotes dispensed.
4. **Atomic State Commit:** performs all deductions against a cloned working map (`tempNotes`). Inventory is updated **only** if `remaining == 0`. If the vault holds enough total value but cannot form the exact amount with existing bill combinations, the transaction is rolled back without mutating vault state.
5. **UI Feedback:** renders an itemized payout breakdown and the updated remaining vault inventory inside a scrollable, read-only `JTextArea`, paired with contextual `JOptionPane` status dialogs.

---

## Technical Architecture

| Component | Java Class / Structure | Responsibility |
| :--- | :--- | :--- |
| **Main Window** | `ATMSimulator extends JFrame` | Initializes layout (`BorderLayout`), window dimensions (`400x400`), and Swing event listeners. |
| **Vault State** | `Map<Integer, Integer> atmNotes` | `HashMap` storing `(denomination -> available_count)`. |
| **Dispensing Buffer** | `Map<Integer, Integer> tempNotes` | Defensive copy enabling rollback-safe transaction evaluation. |
| **Payout Ledger** | `TreeMap<Integer, Integer>` | Ordered map (`Collections.reverseOrder()`) ensuring deterministic descending receipt formatting. |
| **Concurrency** | `SwingUtilities.invokeLater` | Ensures GUI initialization runs safely on the Event Dispatch Thread (EDT). |

---

## Edge Cases Handled

* Non-integer or malformed text input (`NumberFormatException`).
* Zero or negative withdrawal amounts.
* Requests exceeding total available cash (`totalCash < requestedAmount`).
* Exact-change impossibility (e.g., requesting `15 UAH` when the smallest denomination is `10 UAH`, or exhausting smaller bills while higher denominations remain).

---

## Build & Run

**Prerequisites:** JDK 17 or higher with desktop graphics support.

```bash
cd year-1/java-oop/java-atm-simulator/atm-simulator-java
javac ATMSimulator.java
java ATMSimulator
```
