# Word Guessing Game — «Поле чудес» 

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)
![Interface](https://img.shields.io/badge/Interface-CLI-2ea44f?style=flat-square)
![Paradigm](https://img.shields.io/badge/Style-Modular_Procedural-6f42c1?style=flat-square)

An interactive terminal word-guessing game (`pole_chudes.py`) featuring modular state management, strict character validation, dynamic attempt allocation, and real-time masked progress display.

---

## Module Breakdown

| Function | Responsibility |
| :--- | :--- |
| `inp_secret_word()` | Randomly selects a target Ukrainian word from a predefined dictionary (`СОБАКА`, `ВІКНО`, `МОНІТОР`, `АЛГОРИТМ`, `ПРОЦЕСОР`, `БУДИНОК`) and normalizes it to uppercase. |
| `calc_attempts(secret_word)` | Dynamically sets the allowed mistake budget equal to `len(secret_word)`. |
| `inp_symbol()` | Prompts the player in a validation loop until exactly one alphabetic character (`len == 1` and `.isalpha()`) is provided. |
| `check_game(word, attempts)` | Core game loop tracking `used_symbols`, updating masked positions (`_`), decrementing attempts on misses, and returning `"WIN"` or `"LOSE"`. |
| `run_game()` | Orchestrates initialization, execution, and end-of-game summary reporting. |

---

## Gameplay Features

* Prevents penalizing players twice for already-guessed letters (`current_symb in used_symbols`).
* Reveals **all** matching positions of a correctly guessed letter simultaneously.
* Displays a live list of used letters and remaining attempts before each turn.

---

## Run

```bash
python year-1/python-basics/python-word-games/pole_chudes.py
```
