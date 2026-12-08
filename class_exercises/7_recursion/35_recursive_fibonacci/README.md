# Exercise 35 — Recursive Fibonacci (plain and tail recursion)

> Course: Programming Paradigms
> Task author: Piotr Pawlik
> Date: 2026-12-08

## Task

### 🇵🇱 Treść zadania (PL)

1. Napisz funkcję liczącą wartość n-tego wyrazu ciągu Fibonacciego. Funkcja ma wykorzystywać rekurencyjną definicję tego ciągu wg wzoru:

```math
F_n = \begin{cases}
1 & , dla \quad n = 1 \\
1 & , dla \quad n = 2 \\
F_{n-1} + F_{n-2} & , dla \quad n > 2
\end{cases}
```

Ponadto funkcja ma sprawdzać czy jako argument nie dostała wartości ujemnej lub zero i w takim wypadku ma zwracać **None**

Zwróć uwagę na czas obliczeń. Spróbuj dla którego wyrazu ciągu jesteś w stanie policzyć wartość funkcji w akceptowalnym czasie (38, 39, 40 ?)

2. Za czas obliczeń odpowiada algorytm - każde uruchomienie funkcji wywołuje 2 kolejne wywołania - czas obliczeń rośnie wykładniczo. W dodatku obliczenia powtarzają się:

F(5)=F(4)+F(3)

F(4)=F(3)+F(2) -- tu F(3) liczone jest powtórnie.

Lepszym algorytmem będzie **ogonowa** wersja funkcji, która będzie zapamiętywała n-1-wszy i n-2-gi wyraz ciągu **w dodatkowych parametrach**.
Zauważ różnicę w czasie obliczeń dla dużych n (38, 39, 40 ....). Uruchom liczenie 900-tnego wyrazu ciągu (tylko ogonowo!).

### 🇬🇧 Task description (EN)

1. Write a function computing the value of the n-th term of the Fibonacci sequence. The function must use the recursive definition of the sequence, according to the formula:

```math
F_n = \begin{cases}
1 & , for \quad n = 1 \\
1 & , for \quad n = 2 \\
F_{n-1} + F_{n-2} & , for \quad n > 2
\end{cases}
```

In addition, the function must check whether it got a negative value or zero as its argument, and in that case it must return **None**.

Pay attention to the computation time. Find out for which term of the sequence you can compute the value of the function in an acceptable time (38, 39, 40?).

2. The algorithm is responsible for the computation time - every run of the function makes 2 further calls - the computation time grows exponentially. On top of that, the computations repeat:

F(5)=F(4)+F(3)

F(4)=F(3)+F(2) -- here F(3) is computed again.

A better algorithm will be a **tail-recursive** version of the function, which will remember the (n-1)-th and (n-2)-th terms of the sequence **in additional parameters**.
Notice the difference in computation time for large n (38, 39, 40 ...). Run the computation of the 900th term of the sequence (tail recursion only!).

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - `fibo_elem_by_index_recursive` follows the formula directly: it returns `None` for `index <= 0`, 1 for `index` 1 and 2, and otherwise `F(index-1) + F(index-2)` (two recursive calls); `fibo_elem_by_index_caudally(index, last = 1, current = 1)` is tail-recursive: it keeps the two previous terms in `last` and `current`, passes `current` and `last + current` to the next call with `index-1`, returns `current` when `index` reaches 1 or 2 and `None` for `index <= 0`; `main` prints F(38), F(39) and F(40) computed with the plain version and F(900) computed with the tail version, each followed by its computation time in seconds (`perf_counter`). |

## How to run

macOS / Linux:

```bash
python3 main.py
```

Windows:

```powershell
py main.py
```

Example output (the times depend on the computer):

```
39088169
3.701698
63245986
5.949316
102334155
9.593696
54877108839480000051413673948383714443800519309123592724494953427039811201064341234954387521525390615504949092187441218246679104731442473022013980160407007017175697317900483275246652938800
0.000165
```
