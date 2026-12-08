# Exercise 34 — Recursive Mean and Variance (tail and plain recursion combined)

> Course: Programming Paradigms
> Task author: Piotr Pawlik
> Date: 2026-12-04

## Task

### 🇵🇱 Treść zadania (PL)

Spróbujmy połączyć obie metody rekurencji, 'zwykłą' i ogonową, w jednej funkcji. Niech to będzie rekurencyjna wersja funkcji liczącej średnią i wariancję (z Tematu 4). Podobnie jak wtedy funkcja ma zwracać krotkę zawierającą średnią i wariancję listy.
Niech średnia będzie liczona jak w rekurencji ogonowej (w trakcie schodzenia 'w głąb'), a wariancja przy powrotach 'w górę'. Funkcja powinna mieć 3 parametry: listę, długość listy oraz sumę (do wyliczenia średniej, ustawiona na początku na 0).

UWAGA - parametr długość ma przechowywać początkową długość listy (tę z main-a), a nie długość pierwszego parametru z kolejnych wywołań.

Liczenie średniej może być identyczne jak ogonowe liczenie sumy elementów listy w poprzednim zadaniu. Jedynie na koniec, kiedy lista będzie pusta, należy zamiast zwrócenia sumy zwrócić krotkę: sumę podzieloną przez długość oraz 0 początkujące zliczanie sumy kwadratów.

Natomiast zliczanie wariancji przebiega jak liczenie sumy w rekurencji zwykłej, tyle, że sumujemy kwadraty różnic dzielone przez długość i zwracamy krotkę: (średnia, dotychczasowa wariancja).

W main-ie dwukrotnie wywołaj napisaną funkcję z listami [3,3,3,3] oraz [5,6,7,8,9] i wypisz uzyskane wyniki.

UWAGA: W rozwiązaniu nie wolno użyć funkcji sum.

W rozwiązaniach proszę nie odwoływać się do listy jak do tablicy ( czyli poprzez indeks - a więc np. lista[0] nie jest dozwolone)

### 🇬🇧 Task description (EN)

Let's try to combine both recursion methods, 'plain' and tail recursion, in one function. Let it be a recursive version of the function computing the mean and the variance (from Topic 4). As before, the function should return a tuple containing the mean and the variance of the list.
Let the mean be computed like in tail recursion (while going 'down' into the recursion), and the variance on the way back 'up'. The function should have 3 parameters: the list, the length of the list and the sum (for computing the mean, set to 0 at the start).

NOTE - the length parameter must hold the initial length of the list (the one from `main`), not the length of the first parameter in the subsequent calls.

Computing the mean can be identical to the tail-recursive summing of the list elements from the previous exercise. Only at the end, when the list is empty, instead of returning the sum, return a tuple: the sum divided by the length, and 0 that starts accumulating the sum of squares.

Computing the variance, on the other hand, works like summing in plain recursion, except that we sum the squared differences divided by the length and return a tuple: (mean, variance so far).

In `main`, call the function twice, with the lists [3,3,3,3] and [5,6,7,8,9], and print the results.

NOTE: The solution must not use the `sum` function.

In the solutions, do not access the list like an array (i.e. by index - so e.g. `lst[0]` is not allowed).

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - `mean_variance_recursively(array, array_length, total_sum = 0)` computes the mean on the way down, like a tail-recursive sum: it splits the list with `head, *rest = ...` and passes `head + total_sum` to the next call, while `array_length` keeps the initial length; for an empty list it returns `(total_sum / array_length, 0)`; on the way back up each call unpacks the `(mean, variance)` tuple it got, adds its own `(mean - head)² / array_length` to the variance and returns `(mean, variance)`; `main` prints the results for `[3,3,3,3]` and `[5,6,7,8,9]`. |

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
(3.0, 0.0)
(7.0, 2.0)
```
