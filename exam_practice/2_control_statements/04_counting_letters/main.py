def main():

    string = input("")
    key_chars = ('o','O')
    counter = 0

    for char in string:
        if char in key_chars:
            counter += 1

    print(counter)

if __name__ == "__main__":
    main()