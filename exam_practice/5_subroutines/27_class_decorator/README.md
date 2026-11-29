# Exercise 27 — Class-Based String Decorator (spaces to underscores)

> Course: Programming Paradigms — exam practice
> Task author: Claude, based on [class exercise 27 — Class-Based String Decorator (upper)](../../../class_exercises/5_subroutines/27_class_decorator/) by Piotr Pawlik
> Date: 2026-11-21

## Task

### 🇵🇱 Treść zadania (PL)

Przerób zadanie z dekoratorem zamieniającym spacje na podkreślenia (zadanie 22) tak, aby dekorator był klasą a nie funkcją (skopiuj rozwiązanie zadania 22 i tylko zamień funkcję dekoratora na odpowiednią klasę).

### 🇬🇧 Task description (EN)

Rework the exercise with the decorator replacing spaces with underscores ([ex22](../../4_functions/22_underscore_decorator/)) so that the decorator is a class instead of a function (copy the solution of exercise 22 and only replace the decorator function with an appropriate class).

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - exercise 22 with the decorator rewritten as the class `ChangeSpace`: `__init__` stores the decorated function and `__call__(*args, **kwargs)` calls it and returns the result with spaces replaced by `_`; `numer_slownie` is decorated with `@ChangeSpace` and `wyswietl` by hand with `wyswietl = ChangeSpace(wyswietl)`. |

## How to run

macOS / Linux:

```bash
python3 main.py
```

Windows:

```powershell
py main.py
```

Example output (`wyswietl` returns the string with its `end='\n'`, so `print` adds an empty line after it):

```
two_zero_two_six_
Paradygmaty_programowania_są_super

```
