# Exercise 24 — Prime Numbers with a Timing Decorator

> Course: Programming Paradigms — exam practice
> Task author: Claude, based on [class exercise 24 — Prime Numbers with a Timing Decorator](../../../class_exercises/4_functions/24_primes_timing_decorator/) by Piotr Pawlik
> Date: 2026-11-21

## Task

### 🇵🇱 Treść zadania (PL)

Napisz funkcję wyszukującą liczby pierwsze w przedziale [2,n] zwracającą listę znalezionych liczb. Można wykorzystać algorytm z zadania 10 lub zaimplementować sito Eratostenesa.

Napisz dekorator pozwalający na policzenie czasu wykonania 'dekorowanej' funkcji. Można wykorzystać poniższy schemat:

```python
from time import perf_counter

start = perf_counter()
# ...
end = perf_counter()
print(end - start)
```

'Udekoruj' funkcję szukającą liczb pierwszych.

Uruchom funkcję dla n=200000 i wypisz, ile liczb pierwszych znalazła.

Jako zadanie dodatkowe zaimplementuj drugą wersję algorytmu szukania liczb pierwszych i również go udekoruj.

Uruchom obie funkcje i zaobserwuj ich czasy wykonania.

### 🇬🇧 Task description (EN)

Write a function that finds the prime numbers in the interval [2,n] and returns a list of the numbers found. You can use the algorithm from [exercise 10](../../2_control_statements/10_prime_numbers_for_else/) or implement the Sieve of Eratosthenes.

Write a decorator that measures the execution time of the 'decorated' function. You can use the following scheme:

```python
from time import perf_counter

start = perf_counter()
# ...
end = perf_counter()
print(end - start)
```

'Decorate' the function that finds prime numbers.

Run the function for n=200000 and print how many prime numbers it found.

As an additional task, implement a second version of the prime-finding algorithm and decorate it as well.

Run both functions and observe their execution times.

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - the `time` decorator's `wrapper(*args, **kwargs)` measures the call with `perf_counter`, prints the time and returns the result; `prime_numbers(n)` checks the dividers up to the square root with `for-else` (exercise 10), `sieve(n)` is the sieve of Eratosthenes (a list of `n + 1` flags, crossing out the multiples from `checker*checker` with a step of `checker`, then collecting the indexes left `True` with `enumerate`); both are decorated by hand and `main` prints how many primes they find for n = 200000. |

## How to run

macOS / Linux:

```bash
python3 main.py
```

Windows:

```powershell
py main.py
```

Example output (the times depend on the machine):

```
time: 0.1210388746112585
17984
time: 0.008913458324968815
17984
```
