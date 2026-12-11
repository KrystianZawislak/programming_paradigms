# Exercise 40 — Users and Orders (map and filter on objects)

> Course: Programming Paradigms
> Task author: Piotr Pawlik
> Date: 2026-12-09

## Task

### 🇵🇱 Treść zadania (PL)

Skopiuj ponższy kod do swojego programu:

```python
#=========================
class User:
   def __init__(self, dane, zamówienia):
     self.id, self.imie, self.nazwisko, self.aktywny = dane
     self.zamowienia = zamówienia

class Zam:
   def __init__(self, dane):
     self.produkt, self.kwota, self.oplacone = dane


uzytkownicy = [
    User((1,  "Jan", "Kowalski", True), \
             [Zam(("książka", 45, True)), \
              Zam(("słuchawki", 250, True))]),

    User((2,  "Anna", "Nowak", False), \
             [Zam(("laptop", 4500, True))]),

    User((3,  "Marek", "Zieliński", True), \
             [Zam(("myszka", 120, False)), \
              Zam(("monitor", 2200, False))]),

    User((4, "Katarzyna", "Wiśniewska", True), \
             [Zam(("klawiatura", 350, True)), \
              Zam(("podkładka", 50, False)), \
              Zam(("kamera", 400, True))])
]
#=========================
```

Następnie stwórz i wypisz listę użytkowników, którzy złożyli więcej niż jedno zamówienie. Lista ma zawierać napisy zawierające imię, nazwisko i liczbę zamówień (jak w przykładzie: "Anna Nowak: 1" - choć ten wpis akurat się nie pojawi, bo Anna ma tylko jedno zamówienie). W zadaniu użyj map i filter.

Na koniec stwórz listę wszystkich opłaconych zamówień o wartości powyżej 300 zł, ale tylko od aktywnych użytkowników. Wynikowa lista powinna zawierać napisy w postaci: 'Kupujący Wiśniewska: Produkt: klawiatura,  Produkt: kamera'.
Przydatna będzie funkcja która otrzyma User-a, stworzy listę jego zamówień przekraczających 300 zł, zamieni ją na listę odpowiednich napisów, które połączy w jeden napis metodą join. Ten połączony napis wystarczy dodać do napisu z nazwiskiem i zwrócić te połączone napisy. Używamy filter i map.
Uwaga - wynikowa lista może zawierać wpisy osób bez żadnych produktów - np. "Kupujący Kowalski:"

### 🇬🇧 Task description (EN)

Copy the code below into your program (the code above - `User` has `id`, `imie` (first name), `nazwisko` (last name), `aktywny` (active) and `zamowienia` (orders); `Zam` (order) has `produkt` (product), `kwota` (amount) and `oplacone` (paid); `uzytkownicy` is the list of users).

Then create and print the list of users who placed more than one order. The list should contain strings with the first name, the last name and the number of orders (as in the example: "Anna Nowak: 1" - although this entry will not appear, because Anna has only one order). Use `map` and `filter` in this task.

Finally, create the list of all paid orders worth more than 300 zł, but only from active users. The resulting list should contain strings in the form: 'Kupujący Wiśniewska: Produkt: klawiatura,  Produkt: kamera' ("Buyer Wiśniewska: Product: keyboard, Product: camera").
A useful function will be one that gets a User, creates the list of their orders exceeding 300 zł, turns it into a list of the corresponding strings and combines them into one string with the `join` method. It is enough to add this combined string to the string with the last name and return the combined strings. We use `filter` and `map`.
Note - the resulting list may contain entries of people without any products - e.g. "Kupujący Kowalski:".

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - the `User` and `Zam` classes copied from the task; `list_of_order_above_three_hundred` gets one user, uses `filter` to keep the orders that are paid and worth more than 300 zł, `map` to turn each of them into `" Produkt: <product>"` and `", ".join(...)` to combine them, and returns `"Kupujący <last name>:"` with the combined string added; `main` builds the user list, prints the users with more than one order (`filter` on the number of orders, `map` to `"<first name> <last name>: <number of orders>"`) and then the result of mapping the helper function over the active users (`filter` on `aktywny`). |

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
['Jan Kowalski: 2', 'Marek Zieliński: 2', 'Katarzyna Wiśniewska: 3']
['Kupujący Kowalski:', 'Kupujący Zieliński:', 'Kupujący Wiśniewska: Produkt: klawiatura,  Produkt: kamera']
```
