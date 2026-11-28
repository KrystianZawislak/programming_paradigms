def main():

    height = None
    while height != 5:

        height = int(input("")) 
        char = '@' 
        if (height % 3): 
            char = '+'

        for row in range(1, height + 1):
            print(" " * (row - 1), end="")
            print(char * ((height - row) * 2 + 1))
        print()

if __name__ == "__main__":
    main()