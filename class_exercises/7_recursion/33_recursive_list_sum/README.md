# Exercise 33 — Recursive List Sum (plain and tail recursion)

> Course: Programming Paradigms
> Task author: Piotr Pawlik
> Date: 2026-12-02

## Task

### 🇵🇱 Treść zadania (PL)

Napisz rekurencyjną funkcję sumującą elementy listy (lub krotki) zawierającej liczby całkowite (funkcja ma zwracać tę sumę).

Proszę o 2 wersje - 'zwykłą' rekurencję i ogonową.

W wersji ogonowej proszę wykorzystać podział listy na 'głowę' (pierwszy element) i resztę, wykorzystując rozpakowywanie sekwencji (unpacking):

```python
głowa, *reszta = lista
```

a w 'zwykłej' wykorzystując instrukcję `match lista:` w której wystąpi

```python
    case (głowa, *reszta) :
```

Proszę aby w przypadku 'zwykłej' aby wynikiem dla pustej listy było None (co wymaga rozważenia listy jednoelementowej - proszę to także zrobić jako case) a dla ogonowej 0.

W main-ie wywołaj obie funkcje na przykładowych danych, wypisując wyniki dla poniższych dwóch sekwencji (pierwsza jest krotką, a druga jest listą pustą):

```
(1,2,3,4,5)

[ ]
```

Funkcje jako JEDYNY argument wywołania w main-ie mają otrzymywać listę (choć oczywiście w rekurencji ogonowej funkcja powinna mieć dwa parametry).

W rozwiązaniach proszę nie odwoływać się do listy jak do tablicy ( czyli poprzez indeks - a więc np. lista[0] nie jest dozwolone)

### 🇬🇧 Task description (EN)

Write a recursive function that sums the elements of a list (or tuple) containing integers (the function should return this sum).

Please write 2 versions - 'plain' recursion and tail recursion.

In the tail-recursive version, split the list into the 'head' (the first element) and the rest, using sequence unpacking:

```python
head, *rest = lst
```

and in the 'plain' version use the `match lst:` statement, in which there will be

```python
    case (head, *rest) :
```

In the 'plain' version, the result for an empty list should be None (which requires handling a one-element list - please do this as a case as well), and in the tail-recursive version it should be 0.

In `main`, call both functions on sample data, printing the results for the two sequences below (the first one is a tuple, the second one is an empty list):

```
(1,2,3,4,5)

[ ]
```

In `main`, the functions must receive the list as their ONLY call argument (although of course in tail recursion the function should have two parameters).

In the solutions, do not access the list like an array (i.e. by index - so e.g. `lst[0]` is not allowed).

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - `sum_recursive_classic` uses `match` with three cases: an empty sequence returns `None`, a one-element sequence returns its element and `(head, *rest)` returns `head` plus the recursive call on `rest`; `sum_recursive_caudally` is tail-recursive, takes the sequence and the running sum (`total_sum = 0` by default), splits the sequence with `head, *rest = ...`, passes `head + total_sum` to the next call and returns `total_sum` when the sequence is empty; `main` calls both functions on `(1,2,3,4,5)` and `[]`. |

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
15
None
15
0
```
