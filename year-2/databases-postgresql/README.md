# Relational Taxi Service Database 

![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15+-336791?style=flat-square&logo=postgresql&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)
![Driver](https://img.shields.io/badge/Driver-psycopg2-0052CC?style=flat-square)
![Schema](https://img.shields.io/badge/Normalization-3NF-2ea44f?style=flat-square)

A complete **Third Normal Form (3NF)** relational database system for a taxi dispatch domain, spanning pure SQL schema design, analytical multi-table joins, server-side **PL/pgSQL** routines, and transactional Python clients using `psycopg2`.

---

## Database Schema (6 Tables)

| Table | Primary Key | Key Columns & Foreign Key Constraints |
| :--- | :--- | :--- |
| **`clients`** | `client_id` | `full_name`, `phone`, `created_at` (`DEFAULT CURRENT_TIMESTAMP`). |
| **`tariffs`** | `tariff_id` | Pricing tiers (`Standard`, `Comfort`, `Business`) with `base_price` and `price_per_km` (`NUMERIC(10, 2)`). |
| **`drivers`** | `driver_id` | `full_name`, `phone`, `license_number` (`UNIQUE`), `status` (`DEFAULT 'active'`). |
| **`cars`** | `car_id` | `driver_id` → `drivers(driver_id)` (`ON DELETE SET NULL`), `brand`, `model`, `plate_number` (`UNIQUE`), `year`. |
| **`orders`** | `order_id` | `client_id` → `clients` (`ON DELETE CASCADE`), `driver_id` → `drivers` (`ON DELETE SET NULL`), `tariff_id` → `tariffs`, pickup/dropoff addresses, `distance_km`, `total_cost`, `status`. |
| **`payments`** | `payment_id` | 1-to-1 ledger linked via `order_id` (`UNIQUE NOT NULL REFERENCES orders ON DELETE CASCADE`), `amount`, `payment_method`, `status`. |

---

## Files Overview

### `taxi_db.sql`
* Full DDL/DML teardown, creation, and seed dataset.
* Filtered query catalog across tables (`ORDER BY`, `LIKE`, `BETWEEN`, `IN`, `LIMIT`).
* **PL/pgSQL Functions & Procedures:**
  * `calc_order_cost(p_tariff_id, p_distance_km)` — calculates fare with tiered distance discounts (`-5%` for $\ge 15$ km, `-10%` for $\ge 30$ km).
  * `fn_sum_n`, `fn_factorial`, `print_tariff_prices` — iterative/control-flow SQL routines.
  * `add_client`, `add_order` — validated insertion procedures.
  * `get_client_orders`, `driver_report` — reporting routines.
  * `copy_database(p_target_schema)` — dynamic schema backup procedure cloning all `public` tables via `LIKE ... INCLUDING ALL`.

### `taxi_db.py`
* Transactional `psycopg2` client using `autocommit = False` with explicit `connection.commit()` and `connection.rollback()` on errors.
* Reads credentials securely via `os.getenv("DB_PASSWORD")`.
* Recreates schema, seeds sample data, runs 5+ `SELECT` variations, updates driver status (`'on_shift'`), deploys `calc_order_cost`, and invokes it directly from Python.

### `taxi_joins.py`
* Dedicated multi-table relational reporting client demonstrating:
  * **`INNER JOIN`** — matched active entities.
  * **`LEFT JOIN`** — all clients including those with zero orders.
  * **`RIGHT JOIN`** — all orders including those awaiting payment (`NULL` payment fields).
  * **`FULL JOIN`** — complete reconciliation of drivers without cars and unassigned cars (`driver_id IS NULL`).

---

## Setup & Execution

1. **Install the PostgreSQL driver:**
   ```bash
   pip install psycopg2-binary
   ```

2. **Set your database password environment variable:**
   ```powershell
   # Windows PowerShell
   $env:DB_PASSWORD="your_postgres_password"
   ```
   ```bash
   # Linux / macOS / Git Bash
   export DB_PASSWORD="your_postgres_password"
   ```

3. **Run the Python clients or SQL script:**
   ```bash
   python year-2/databases-postgresql/taxi_db.py
   python year-2/databases-postgresql/taxi_joins.py

   # Or execute the complete SQL suite directly via psql:
   psql -U postgres -d postgres -f year-2/databases-postgresql/taxi_db.sql
   ```
