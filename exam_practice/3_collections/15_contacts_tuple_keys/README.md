# Exercise 15 — Contacts (dictionary with tuple keys)

> Course: Programming Paradigms — exam practice
> Task author: Claude, based on [class exercise 15 — Contacts (dictionary with tuple keys)](../../../class_exercises/3_collections/15_contacts_tuple_keys/) by Piotr Pawlik
> Date: 2026-11-21

## Task

### 🇵🇱 Treść zadania (PL)

Dany jest "spis kontaktów" w postaci słownika:

```python
kontakty = {('Anna', 'Zielińska'):"501202303", ('Marek', 'Wiśniewski'):"698777111" , ('Ewa', 'Zielińska'): "722444555"}
```

Wypisz numer telefonu Marka Wiśniewskiego (jednym printem - używając słownika).
Napisz kod, który wypisze (używając pętli, przechodzącej po całym słowniku) numery telefonu obu Zielińskich.

### 🇬🇧 Task description (EN)

A "contact list" is given as a dictionary:

```python
contacts = {('Anna', 'Zielińska'):"501202303", ('Marek', 'Wiśniewski'):"698777111" , ('Ewa', 'Zielińska'): "722444555"}
```

Print Marek Wiśniewski's phone number (with one `print` - using the dictionary).
Write code that prints (using a loop going over the whole dictionary) the phone numbers of both Zielińskas.

## Files

| File      | Description |
| --------- | ----------- |
| `main.py` | Solution - the dictionary with `(name, surname)` tuple keys; one `print` reads Marek Wiśniewski's number by the tuple key, and a `for name, surname in contacts` loop unpacks every key and prints the numbers of both Zielińska contacts. |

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
698777111
501202303
722444555
```
