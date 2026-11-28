def main():

    string = input("")
    key_chars = ('o','O')

    for i, char in enumerate(string):
        if char in key_chars:
            print(char, i)

if __name__ == "__main__":
    main()