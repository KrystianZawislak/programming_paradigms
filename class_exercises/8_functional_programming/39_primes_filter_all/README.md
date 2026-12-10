# Exercise 39 — Prime Numbers (filter, all, inner function and lambda)

> Course: Programming Paradigms
> Task author: Piotr Pawlik
> Date: 2026-12-09

## Task

### 🇵🇱 Treść zadania (PL)

Napisz 2 wersje funkcji zwracającej listę liczb pierwszych mniejszych od podanego argumentu n.

W pierwszej wersji funkcji napisz w niej funkcję wewnętrzną, która ma sprawdzać, czy jej parametr jest liczbą pierwszą (niech ta funkcja nazywa się czyPierwsza). W tym celu niech tworzy, za pomocą funkcji map, listę reszt z dzielenia parametru przez wszystkie liczby mniejsze od niej. Uzyskaną listę niech sprawdzi funkcja all pod katem obecności w niej zer. Jeżeli będzie jakiekolwiek 0 to all zwróci False, dla wszystkich niezerowych zwróci True.

Główna funkcja ma tylko zwracać wynik wywołania funkcji filter z funkcją wewnętrzną jako argumentem, filtrującą listę liczb od 2 do n.

W drugiej wersji funkcji zastąp funkcję wewnętrzną wyrażeniem lambda, w którym zamiast funkcji map wykorzystaj wyrażenie generatorowe (podobne do list comprehension ale z nawiasami ( ) zamiast [ ])

W main wypisz wyniki obu funkcji dla argumentu 30

### 🇬🇧 Task description (EN)

Write 2 versions of a function returning the list of prime numbers smaller than the given argument n.

In the first version of the function, write an inner function in it that checks whether its parameter is a prime number (let this function be called `czyPierwsza`, "isPrime"). To do this, let it create, with the `map` function, the list of remainders of dividing the parameter by all numbers smaller than it. Let the `all` function check the resulting list for zeros. If there is any 0, `all` will return False; if all of them are non-zero, it will return True.

The main function should only return the result of calling the `filter` function with the inner function as its argument, filtering the list of numbers from 2 to n.

In the second version of the function, replace the inner function with a lambda expression, in which you use a generator expression (similar to a list comprehension, but with parentheses ( ) instead of [ ]) instead of the `map` function.

In `main`, print the results of both functions for the argument 30.

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - `primes_smaller_than_number_a` defines an inner function `isPrime` (the task calls it `czyPierwsza`), which uses `map` to build the remainders of dividing the number by every number from 2 up to it and returns `all(...)` of them, and then only returns `filter(isPrime, range(2, number))`; `primes_smaller_than_number_b` returns the same `filter`, but with a lambda that passes a generator expression of the remainders to `all` instead of the inner function and `map`; `main` prints the results of both functions for 30, turned into lists with `list(...)`. |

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
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```
