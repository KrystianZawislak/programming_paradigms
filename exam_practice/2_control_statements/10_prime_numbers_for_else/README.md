# Exercise 10 — Prime Numbers 100-200 (for-else)

> Course: Programming Paradigms — exam practice
> Task author: Claude, based on [class exercise 10 — Prime Numbers (for-else)](../../../class_exercises/2_control_statements/10_prime_numbers_for_else/) by Piotr Pawlik
> Date: 2026-11-21

## Task

### 🇵🇱 Treść zadania (PL)

Napisz program znajdujący (i wypisujący) wszystkie liczby pierwsze z zakresu 100-200. Wykorzystaj dwie pętle for z czego jedna ma być typu for-else.

### 🇬🇧 Task description (EN)

Write a program that finds (and prints) all prime numbers in the range 100-200. Use two `for` loops, one of which must be a for-else loop.

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - the outer `for` goes over 100-200, the inner `for` tries every divider from 2 to `number - 1` and `break`s at the first one that divides the number; the `else` of the inner loop runs only without `break`, so it prints the primes. |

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
101
103
107
109
113
127
131
137
139
149
151
157
163
167
173
179
181
191
193
197
199
```
