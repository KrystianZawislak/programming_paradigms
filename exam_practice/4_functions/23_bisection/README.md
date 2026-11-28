# Exercise 23 — Bisection Method

> Course: Programming Paradigms — exam practice
> Task author: Claude, based on [class exercise 23 — Bisection Method](../../../class_exercises/4_functions/23_bisection/) by Piotr Pawlik
> Date: 2026-11-21

## Task

### 🇵🇱 Treść zadania (PL)

Napisz funkcję wyznaczającą miejsce zerowe dowolnej funkcji f(x) w zadanym przedziale, metodą bisekcji. Funkcja powinna otrzymywać 4 parametry: funkcję f, oraz x1, x2 jako początek i koniec przedziału w którym należy szukać miejsca zerowego a także eps - dokładność obliczeń

Za pomocą napisanej funkcji należy wyznaczyć miejsce zerowe:

- cosinusa w przedziale (0 , 3) oraz
- wielomianu (funkcja do samodzielnego napisania):

  $$y = x^3 - x - 2$$

  w przedziale (-5, 5) - z dokładnością 0.0001

### 🇬🇧 Task description (EN)

Write a function that finds the root of any function f(x) in a given interval, using the bisection method. The function should take 4 parameters: the function f, x1 and x2 as the start and the end of the interval in which the root should be searched for, and eps - the accuracy of the computation.

Using the function, find the root of:

- cosine in the interval (0 , 3) and
- the polynomial (a function to be written yourself):

  $$y = x^3 - x - 2$$

  in the interval (-5, 5) - with the accuracy 0.0001

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - `bisec(f, x1, x2, eps=0.0001)` gets the function as a parameter, and while both `|f(center)|` and the width of the interval are greater than `eps` it recomputes the middle and keeps the half where `f` changes sign (`f(x1) * f(center) < 0`); `polynomial` is x³ - x - 2; `main` prints the zero of `math.cos` in (0, 3) and of the polynomial in (-5, 5). |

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
1.57086181640625
1.5213775634765625
```
