# Exercise 11 — Sums of Tuples

> Course: Programming Paradigms — exam practice
> Task author: Claude, based on [class exercise 11 — Sums of Tuples](../../../class_exercises/3_collections/11_tuple_sums/) by Piotr Pawlik
> Date: 2026-11-21

## Task

### 🇵🇱 Treść zadania (PL)

Napisz program, która dla listy dwuelementowych krotek stworzy nową listę (z użyciem append) zawierającą sumy elementów tych krotek. Program ma wypisać stworzoną listę. Do sumowania proszę nie używać funkcji sum.

W programie posumuj krotki listy:
`[(2,9),(4,11),(6,13),(8,15),(10,17)]` (ma 'wyjść' `[11,15,19,23,27]`)

### 🇬🇧 Task description (EN)

Write a program that, for a list of two-element tuples, creates a new list (using `append`) containing the sums of the elements of these tuples. The program should print the created list. Do not use the `sum` function for summing.

In the program, sum the tuples of the list:
`[(2,9),(4,11),(6,13),(8,15),(10,17)]` (the result should be `[11,15,19,23,27]`)

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - a `for x, y in list_of_tuples` loop unpacks every pair and `append`s `x + y` to a new list, without `sum`; the commented-out line is the same thing as a list comprehension. |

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
[11, 15, 19, 23, 27]
```
