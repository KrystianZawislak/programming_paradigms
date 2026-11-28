# Exercise 9 — Making 50 zł from Coins

> Course: Programming Paradigms — exam practice
> Task author: Claude, based on [class exercise 9 — Making 100 zł from Coins](../../../class_exercises/2_control_statements/09_coins_100_zl/) by Piotr Pawlik
> Date: 2026-11-21

## Task

### 🇵🇱 Treść zadania (PL)

Napisz program znajdujący wszystkie możliwości złożenia 50zł z nominałów 1, 2 oraz 5 zł. Należy wypisać liczbę możliwych kombinacji.

### 🇬🇧 Task description (EN)

Write a program that finds all the ways to make 50 zł from 1, 2 and 5 zł coins. Print the number of possible combinations.

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - three nested `for` loops go over every possible number of 1, 2 and 5 zł coins (0-50, 0-25 and 0-10), every combination that sums up to 50 zł is appended to a list, and the length of the list is printed. |

## How to run

macOS / Linux:

```bash
python3 main.py
```

Windows:

```powershell
py main.py
```

Example output:

```
146
```
