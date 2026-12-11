class User:
   def __init__(self, dane, zamówienia):
     self.id, self.imie, self.nazwisko, self.aktywny = dane
     self.zamowienia = zamówienia

class Zam:
   def __init__(self, dane):
     self.produkt, self.kwota, self.oplacone = dane

def list_of_order_above_three_hundred(the_user: User):
   
   return f"Kupujący {the_user.nazwisko}:" + ", ".join(map(lambda rekord: f" Produkt: {rekord.produkt}", filter(lambda zamowienie: zamowienie.kwota > 300 and zamowienie.oplacone, the_user.zamowienia)))

def main():
   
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

    print(list(map(lambda user: f"{user.imie} {user.nazwisko}: {len(user.zamowienia)}", filter(lambda user: len(user.zamowienia) > 1, uzytkownicy))))

    print(list(map(list_of_order_above_three_hundred, filter(lambda user: user.aktywny, uzytkownicy))))

if __name__ == "__main__":
    main()