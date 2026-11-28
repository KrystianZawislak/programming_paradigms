# Exercise 17 — Words to Number (60-99)

> Course: Programming Paradigms — exam practice
> Task author: Claude, based on [class exercise 17 — Words to Number (20-59)](../../../class_exercises/3_collections/17_words_to_number/) by Piotr Pawlik
> Date: 2026-11-21

## Task

### 🇵🇱 Treść zadania (PL)

Napisz funkcję, która otrzymuje napis zawierający słownie opisaną liczbę z zakresu 60-99 (np. 'siedemdziesiąt trzy') i zamienia ją na 'prawdziwą' liczbę całkowitą (73). Wykorzystaj słownik. Może być przydatna metoda split (`napis.split()`) dzieląca napis na wyrazy.

### 🇬🇧 Task description (EN)

Write a function that takes a string containing a number in the range 60-99 written in words (e.g. 'seventy three') and converts it into a 'real' integer (73). Use a dictionary. The `split` method (`string.split()`), which splits a string into words, may be useful.

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - `to_num(string)` uses a dictionary of the tens 60-90 and the units 1-9; if the string has a space it is `split()` into the tens and the unit and their values are added, otherwise the single word (a round ten) is looked up; `main` prints a few example conversions. |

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
73
70
3
```
