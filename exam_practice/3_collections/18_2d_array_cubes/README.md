# Exercise 18 — 2D Array from Lists (cubes)

> Course: Programming Paradigms — exam practice
> Task author: Claude, based on [class exercise 18 — 2D Array from Lists](../../../class_exercises/3_collections/18_2d_array_from_lists/) by Piotr Pawlik
> Date: 2026-11-21

## Task

### 🇵🇱 Treść zadania (PL)

Napisz program, który stworzy tablicę dwuwymiarową przy użyciu list - tak aby można się było odwołać do elementu takiej tablicy jak np. w C (pierwszy element - `tab[0][0]`). Niech "tablica" ma rozmiar 4x6 i niech zostanie utworzona jednym poleceniem wypełniającym ją jednocześnie zerami. Następnie należy wypełnić tablicę sześcianami kolejnych liczb całkowitych począwszy od 1 i wypisać.

### 🇬🇧 Task description (EN)

Write a program that creates a two-dimensional array using lists - so that an element of the array can be accessed like e.g. in C (the first element - `tab[0][0]`). Let the "array" have the size 4x6 and let it be created with one statement that fills it with zeros at the same time. Then fill the array with the cubes of consecutive integers starting from 1 and print it.

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - one nested list comprehension creates 4 rows of 6 zeros, so the elements are accessed C-style as `cubes[row][col]`; two nested `for` loops fill it row by row with the cubes of consecutive integers from 1 (`cubes[0][0] = 1`, `cubes[0][1] = 8`, ...) and the array is printed. |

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
[[1, 8, 27, 64, 125, 216], [343, 512, 729, 1000, 1331, 1728], [2197, 2744, 3375, 4096, 4913, 5832], [6859, 8000, 9261, 10648, 12167, 13824]]
```
