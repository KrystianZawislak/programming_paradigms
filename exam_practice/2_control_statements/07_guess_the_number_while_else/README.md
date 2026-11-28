# Exercise 7 — Guess the Number 1-20 (while-else)

> Course: Programming Paradigms — exam practice
> Task author: Claude, based on [class exercise 7 — Guess the Number (while-else)](../../../class_exercises/2_control_statements/07_guess_the_number_while_else/) by Piotr Pawlik
> Date: 2026-11-21

## Task

### 🇵🇱 Treść zadania (PL)

Napisz program, który wylosuje liczbę całkowitą z zakresu 1-20 a następnie pozwoli na zgadnięcie tej liczby w 4 próbach. Program ma podawać po każdej nieudanej próbie, czy podana liczba jest większa czy mniejsza od wylosowanej. Po osiągnięciu zadanej liczby nieudanych prób program ma wypisać komunikat o porażce (razem z wylosowaną liczbą), a w wypadku zgadnięcia, komunikat o sukcesie. W programie należy wykorzystać konstrukcję while-else.

Przykład losowania liczb w Pythonie (do przerobienia i wykorzystania):

```python
import random

print(random.randint(1, 10))
```

### 🇬🇧 Task description (EN)

Write a program that draws a random integer from the range 1-20 and then lets the user guess it in 4 attempts. After each failed attempt the program should say whether the given number is greater or smaller than the drawn one. After the given number of failed attempts the program should print a failure message (together with the drawn number), and in case of a correct guess - a success message. Use the while-else construct in the program.

An example of drawing random numbers in Python (to be adapted and used):

```python
import random

print(random.randint(1, 10))
```

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - draws a number from 1-20 with `random.randint`; `while attempts < 4` reads a guess, prints the success message and `break`s when it is right, otherwise prints "Higher" or "Lower" and counts the attempt; the `else` of the loop runs only without `break` and prints the defeat message with the drawn number. |

## How to run

macOS / Linux:

```bash
python3 main.py
```

Windows:

```powershell
py main.py
```

Example input/output (the drawn number was 13):

```
10
Higher
15
Lower
13
Victory 13
```

```
1
Higher
2
Higher
20
Lower
4
Higher
Defeat 13
```
