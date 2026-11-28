# Exercise 6 — Multiplication Table 12x12

> Course: Programming Paradigms — exam practice
> Task author: Claude, based on [class exercise 6 — Multiplication Table](../../../class_exercises/2_control_statements/06_multiplication_table/) by Piotr Pawlik
> Date: 2026-11-21

## Task

### 🇵🇱 Treść zadania (PL)

Napisz program wypisujący tabliczkę mnożenia 12x12 w postaci jak poniżej:

```
    |   1   2   3   4   5   6   7   8   9  10  11  12
-----------------------------------------------------
  1 |   1   2   3   4   5   6   7   8   9  10  11  12
  2 |   2   4   6   8  10  12  14  16  18  20  22  24
  3 |   3   6   9  12  15  18  21  24  27  30  33  36
itd.
```

Liczby powinny być w kolumnach z wyrównaniem do prawej. W wersji uproszczonej można pominąć "ozdobniki" (linie oraz numery kolumn i wierszy). Do wyrównania użyj formatowania wydruku f-napisami (np. `{x:4}` wypisuje x na 4 pozycjach).

**UWAGA:** Aby wypisywać liczby kilkoma printami w jednym wierszu należy ustawić dodatkowy parametr funkcji print - `end`:

Na przykład:

```python
print(5, end="")
print(6, end="")
```

wypisze:

```
56
```

### 🇬🇧 Task description (EN)

Write a program that prints a 12x12 multiplication table in the form below:

```
    |   1   2   3   4   5   6   7   8   9  10  11  12
-----------------------------------------------------
  1 |   1   2   3   4   5   6   7   8   9  10  11  12
  2 |   2   4   6   8  10  12  14  16  18  20  22  24
  3 |   3   6   9  12  15  18  21  24  27  30  33  36
etc.
```

The numbers should be in right-aligned columns. In the simplified version you can skip the "decorations" (lines and column/row numbers). For the alignment use output formatting with f-strings (e.g. `{x:4}` prints x on 4 positions).

**NOTE:** To print numbers with several `print` calls in one line, set the additional parameter of `print` - `end`:

For example:

```python
print(5, end="")
print(6, end="")
```

prints:

```
56
```

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - split into functions: `starting_row` prints the header with the column numbers, `separate` the line of 53 dashes, `indentify` the row number (`{id:3} |`) and `record` one product (`{number*factor:4}`); `print_rows` goes over `1..12` in two nested `for` loops, and every number is printed with `end=''` and right-aligned with f-string widths. |

## How to run

macOS / Linux:

```bash
python3 main.py
```

Windows:

```powershell
py main.py
```

The nested `" "` quotes in `f"{" " * 4}|"` need Python 3.12 or newer.

Example output:

```
    |   1   2   3   4   5   6   7   8   9  10  11  12
-----------------------------------------------------
  1 |   1   2   3   4   5   6   7   8   9  10  11  12
  2 |   2   4   6   8  10  12  14  16  18  20  22  24
  3 |   3   6   9  12  15  18  21  24  27  30  33  36
  4 |   4   8  12  16  20  24  28  32  36  40  44  48
  5 |   5  10  15  20  25  30  35  40  45  50  55  60
  6 |   6  12  18  24  30  36  42  48  54  60  66  72
  7 |   7  14  21  28  35  42  49  56  63  70  77  84
  8 |   8  16  24  32  40  48  56  64  72  80  88  96
  9 |   9  18  27  36  45  54  63  72  81  90  99 108
 10 |  10  20  30  40  50  60  70  80  90 100 110 120
 11 |  11  22  33  44  55  66  77  88  99 110 121 132
 12 |  12  24  36  48  60  72  84  96 108 120 132 144
```
