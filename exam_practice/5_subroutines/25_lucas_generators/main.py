def lucas_range(n):
    index = 0
    last = 2
    current = 1
    while (index < n):
        yield last 
        index += 1
        current, last = current + last, current

def lucas_inf():
    index = 0
    last = 2
    current = 1
    while True:
        yield last 
        index += 1
        current, last = current + last, current

def main():

    for elem in lucas_range(10):
        print(elem, end=", ")
    print()

    gen = lucas_inf()
    for i, elem in enumerate(gen):
        print(elem, end=", ")
        if i == 9:
            break
    print()

    for i, elem in enumerate(gen):

        if elem % 3 == 0:
            print(elem, end=", ")

        if i == 9:
            break
    print()

    for i, elem in enumerate(gen):

        if elem % 2 == 0:
            print(elem, end=", ")

        if i == 9:
            break
    print()



if __name__ == "__main__":
    main()