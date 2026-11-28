def main():

    month = int(input(''))

    match month:
        case 1:
            print("January")
        case 2:
            print("February")
        case 3:
            print("March")
        case 4:
            print("April")
        case 5:
            print("May")
        case 6:
            print("June")
        case 9:
            print("September")
        case 10:
            print("October")
        case 11:
            print("November")
        case 12:
            print("December")
        case 7 | 8:
            print("HOLIDAYS!")
        case _:
            print("Unknown")

if __name__ == "__main__":
    main()