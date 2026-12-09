# Exercise 36 — Cubes of Odd Numbers (generator expression, map and filter)

> Course: Programming Paradigms
> Task author: Piotr Pawlik
> Date: 2026-12-09

## Task

### 🇵🇱 Treść zadania (PL)

Napisz dwie wersje funkcji, która dostaje listę liczb a zwraca listę sześcianów (trzeciej potęgi) nieparzystych wartości z listy wejściowej.

W pierwszej wersji utwórz zadaną listę poprzez wyrażenie generatorowe (podobne do list comprehension ale z nawiasami ( ) zamiast [ ]).

W drugiej wersji wykorzystaj funkcje filter i map, które otrzymają odpowiednie funkcje do działania na liście w postaci wyrażeń lambda.

W main uruchom obie funkcje na liście [1,2,3,4,5]

### 🇬🇧 Task description (EN)

Write two versions of a function that gets a list of numbers and returns a list of the cubes (third powers) of the odd values from the input list.

In the first version, create the required list with a generator expression (similar to a list comprehension, but with parentheses ( ) instead of [ ]).

In the second version, use the functions `filter` and `map`, which will get the appropriate functions for working on the list in the form of lambda expressions.

In `main`, run both functions on the list [1,2,3,4,5].

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - `odd_numbers_to_cubes_generator` returns a generator expression that cubes the numbers and keeps only the odd ones (`if number % 2 != 0`); `odd_numbers_to_cubes_map_filter` returns the same values as `filter` (a lambda keeping the odd numbers) nested inside `map` (a lambda cubing them); `main` runs both functions on `[1,2,3,4,5]` and turns their results into lists with `list(...)` before printing. |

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
[1, 27, 125]
[1, 27, 125]
```
