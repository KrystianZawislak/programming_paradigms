# Exercise 5 — Indexes of 'o' and 'O'

> Course: Programming Paradigms — exam practice
> Task author: Claude, based on [class exercise 5 — Indexes of 'a' and 'A'](../../../class_exercises/2_control_statements/05_letter_indexes_enumerate/) by Piotr Pawlik
> Date: 2026-11-21

## Task

### 🇵🇱 Treść zadania (PL)

Napisz drugą wersję programu z zadania 4, która zamiast zliczać litery 'O' i 'o' wypisze ich położenia (indeksy). Należy użyć pętli for BEZ range. Ponadto w programie nie może wystąpić żadne działanie arytmetyczne (dodawanie, odejmowanie ...) - podpowiedź: enumerate.

### 🇬🇧 Task description (EN)

Write a second version of the program from [exercise 4](../04_counting_letters/) which, instead of counting the letters 'O' and 'o', prints their positions (indexes). Use a `for` loop WITHOUT `range`. Moreover, no arithmetic operation (addition, subtraction ...) may appear in the program - hint: `enumerate`.

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - `for i, char in enumerate(string)` gives the index of every character without `range` or any arithmetic, and `if char in key_chars` (the tuple `('o', 'O')`) prints the letter with its index. |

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
O 0
o 7
o 10
o 15
o 18
O 22
```
