# Bank Exchange Rate API Tracker 

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)
![Library](https://img.shields.io/badge/HTTP-requests-0052CC?style=flat-square)
![Format](https://img.shields.io/badge/Data-REST_%7C_JSON-2ea44f?style=flat-square)

A Python command-line utility (`dz_api.py`) that retrieves live foreign exchange rates (`USD` and `EUR` against `UAH`) from two major Ukrainian banking REST APIs — **PrivatBank** and **Monobank** — normalizes their heterogeneous JSON schemas, and renders a side-by-side comparison matrix in the terminal.

---

## Integrated API Endpoints

| Bank | Endpoint URL | Schema Characteristics |
| :--- | :--- | :--- |
| **PrivatBank** | `https://api.privatbank.ua/p24api/pubinfo?json&exchange&coursid=5` | Returns string currency codes (`ccy`: `"USD"`, `"EUR"`) with string-encoded `buy` and `sale` values. |
| **Monobank** | `https://api.monobank.ua/bank/currency` | Returns numeric **ISO 4217** currency codes (`currencyCodeA`, `currencyCodeB`) with `rateBuy`, `rateSell`, or fallback `rateCross`. |

---

## Data Normalization Logic

* Filters PrivatBank records strictly for `USD` and `EUR`, casting rates to `float`.
* Maps Monobank ISO 4217 pairs against Ukrainian Hryvnia (`currencyCodeB == 980`):
  * `840` → `USD`
  * `978` → `EUR`
* Guards against missing `rateSell` / `rateBuy` fields by falling back to `rateCross`.
* Validates that the Monobank response payload is a JSON `list` (handling rate-limit dictionary error payloads gracefully without crashing).
* Formats all numerical output to 4 decimal places (`:.4f`) inside a fixed-width ASCII table.

---

## Setup & Run

```bash
pip install requests
python year-1/python-basics/bank-api-tracker/dz_api.py
```
