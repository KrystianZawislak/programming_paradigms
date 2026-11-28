def main():

    string = input()
    chars_in_string = set()

    for char in string:

        if char in chars_in_string:
            continue
        chars_in_string.add(char)

        print(char + ": ", end='')

        counter = 0

        for index, c in enumerate(string):

            if char == c:
                print(index, end=" ")
                counter += 1
        print(f"({counter})")

if __name__ == "__main__":
    main()