# Exercise 38 — Prepending a Number to Lists with an Even Value (any, map, filter)

> Course: Programming Paradigms
> Task author: Piotr Pawlik
> Date: 2026-12-09

## Task

### 🇵🇱 Treść zadania (PL)

Napisz funkcję, która otrzymuje liczbę oraz listę list z liczbami całkowitymi. Funkcja ma na początek każdej listy dodawać otrzymaną liczbę, pod warunkiem, ze lista zawierała przynajmniej jedną wartość parzystą. Listy bez takiej wartości powinny być usuwane.

Przykładowo dla listy: [[1,2,3], [1,3,5], [2,4,6]

i liczby 7 wynikiem powinno być [[7, 1, 2, 3], [7, 2, 4, 6]]

Należy wykorzystać funkcje: any, map, filter.

Nie należy używać list comprehension (ani analogicznych wyrażeń np. generatorowych). Nie wolno też użyć instrukcji if.

### 🇬🇧 Task description (EN)

Write a function that gets a number and a list of lists of integers. The function should add the given number at the beginning of each list, provided that the list contained at least one even value. Lists without such a value should be removed.

For example, for the list: [[1,2,3], [1,3,5], [2,4,6]]

and the number 7, the result should be [[7, 1, 2, 3], [7, 2, 4, 6]].

Use the functions: `any`, `map`, `filter`.

Do not use list comprehensions (or analogous expressions, e.g. generator expressions). The `if` statement is not allowed either.

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - `add_number_if_any_even` returns a `map` object: `filter` keeps only the lists for which `any` finds an even value (an inner `map` turns each value into `value % 2 == 0`), and the outer `map` builds a new list `[number] + series` for each of them, so the input lists are not modified; `main` calls it with 7 and `[[1,2,3], [1,3,5], [2,4,6]]` and turns the result into a list with `list(...)` before printing. |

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
[[7, 1, 2, 3], [7, 2, 4, 6]]
```
