# Object-Oriented Design & Type Systems 

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)
![Typing](https://img.shields.io/badge/Typing-Generic%5BT%5D_%7C_TypeVar-2ea44f?style=flat-square)
![Protocols](https://img.shields.io/badge/Dunder-__eq___%7C___hash__-6f42c1?style=flat-square)

Year 2 coursework demonstrating static type parameterization, generic container design, deterministic hashing/equality protocols, and dynamic collection indexing in Python.

---

## Modules Breakdown

### 1. `bank_account.py` — Parametric Polymorphism & Generics

Implements type-safe banking abstractions capable of operating over heterogeneous account identifier types without duplicating business logic:

* **`T = TypeVar('T')`:** parameterizes identifier types statically across both domain and container classes.
* **`Account(Generic[T])`:** encapsulates `_id: T`, `_name: str`, `_credit: int`, and `_personal: float`, exposing typed getters and `get_available() -> float` (combined credit + personal funds).
* **`Bank(Generic[T])`:** accepts any `Sequence[Account[T]]` and provides `find_by_id(account_id: T) -> Account[T] | None` and `print_info()`.
* **Demonstrated Instantiations:**
  * `Bank[int]` with numeric IDs (`1001`, `1002`, `1003`, missing `9999`).
  * `Bank[str]` with string tokens (`"sid5523"`, `"ua-7701"`, missing `"unknown"`).

### 2. `cat_factory.py` — Hashing, Equality & Interactive CRUD CLI

Models stateful entity generation, custom Python object protocols, and multi-index synchronization:

* **`Cat` Class:**
  * Auto-incrementing class-level ID sequence (`Cat.counter`).
  * Value-based `__eq__` returning `NotImplemented` for incompatible types.
  * Deterministic tuple hashing (`hash((self.id, self.type))`) preserving Python's hash-equality invariant so instances can live safely inside `set`s and dictionary keys.
* **Synchronized Multi-View Indexing (`update`):** maintains both a unique breed set (`set`) and a breed-to-instances index (`collections.defaultdict(list)`) across 20 breeds.
* **Interactive CLI Loop:** supports dynamic generation, inspection (`show`), index-based deletion, and menu-driven insertion with input validation.

---

## Run

```bash
python year-2/oop-python/bank_account.py
python year-2/oop-python/cat_factory.py
```
