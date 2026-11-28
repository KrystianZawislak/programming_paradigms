def main():

    contacts = {('Anna', 'Zielińska'):"501202303", ('Marek', 'Wiśniewski'):"698777111" , ('Ewa', 'Zielińska'): "722444555"}

    print(contacts[('Marek', 'Wiśniewski')])

    for name, surname in contacts:

        if surname == "Zielińska":
            print(contacts[(name, surname)]) 

if __name__ == "__main__":
    main()