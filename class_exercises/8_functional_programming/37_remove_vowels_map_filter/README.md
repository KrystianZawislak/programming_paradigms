# Exercise 37 — Removing Vowels (map, filter, join)

> Course: Programming Paradigms
> Task author: Piotr Pawlik
> Date: 2026-12-09

## Task

### 🇵🇱 Treść zadania (PL)

Napisz funkcję, która otrzymuje listę napisów i z każdego napisu usuwa samogłoski. W efekcie powinna być zwracana lista (w postaci obiektu map) napisów bez samogłosek.

Należy wykorzystać funkcje map i filter. Dla każdego napisu w liście (map) wyrzucamy z niego samogłoski (filter, który sprawdza czy litera nie znajduje się w napisie "aeouiy" - wynikiem takiego filtra będzie lista liter napisu nie będących samogłoskami; z tej listy należy join-em utworzyć napis z wyrzuconymi samogłoskami).

Przetestuj funkcję na liście ["ala", "ma", "kota"]

Nie należy używać list comprehension (ani analogicznych wyrażeń np. generatorowych)

### 🇬🇧 Task description (EN)

Write a function that gets a list of strings and removes the vowels from each string. As a result, it should return a list (in the form of a map object) of the strings without vowels.

Use the functions `map` and `filter`. For each string in the list (`map`), we throw the vowels out of it (a `filter` that checks whether a letter is not in the string "aeouiy" - the result of such a filter will be the list of the letters of the string that are not vowels; from this list, use `join` to build a string with the vowels removed).

Test the function on the list ["ala", "ma", "kota"].

Do not use list comprehensions (or analogous expressions, e.g. generator expressions).

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - `delete_vowels` returns a `map` object: for each word in the list, a lambda uses `filter` (a lambda keeping the characters not in `"aeouiy"`) on the letters of that word and joins the remaining letters back into a string with `"".join(...)`; `main` tests it on `["ala", "ma", "kota"]` and turns the result into a list with `list(...)` before printing. |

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
['l', 'm', 'kt']
```
