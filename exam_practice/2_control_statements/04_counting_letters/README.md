# Exercise 4 — Counting 'o' and 'O'

> Course: Programming Paradigms — exam practice
> Task author: Claude, based on [class exercise 4 — Counting 'a' and 'A'](../../../class_exercises/2_control_statements/04_counting_letters/) by Piotr Pawlik
> Date: 2026-11-21

## Task

### 🇵🇱 Treść zadania (PL)

Napisz program, który policzy (i wypisze) ile, w napisie wprowadzonym z klawiatury, znajduje się liter 'o' i 'O' (łącznie - wynikiem ma być jedna liczba). Użyj pętli for. W zadaniu może tylko raz wystąpić instrukcja if. NIE WOLNO używać range, lower ani count.

### 🇬🇧 Task description (EN)

Write a program that counts (and prints) how many letters 'o' and 'O' there are in a string entered from the keyboard (together - the result should be one number). Use a `for` loop. The `if` statement may appear only once in the program. You MUST NOT use `range`, `lower` or `count`.

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - a `for` loop goes over the characters of the input string and a single `if char in key_chars` (the tuple `('o', 'O')`) increments the counter; no `range`, `lower` or `count`. |

## How to run

macOS / Linux:

```bash
python3 main.py
```

Windows:

```powershell
py main.py
```

Example input/output:

```
Ola ma ogromnego kota O
6
```
