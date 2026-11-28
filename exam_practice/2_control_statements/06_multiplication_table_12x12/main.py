def starting_row():

    print(f"{" " * 4}|", end='')
    
    for number in range(1,12+1):
        print(f"{number:4}", end='')

def separate():
    print(f"\n{'-'*53}\n", end='')

def indentify(id):
    print(f"{id:3} |", end='')

def record(number, factor):
    print(f"{(number*factor):4}", end='')

def print_rows():

    numbers = list(range(1,12+1))

    for number in numbers:
        indentify(number)
        
        for factor in numbers:
            record(number, factor)
        print()
    print()

def main():
    starting_row()
    separate()
    print_rows()
    

if __name__ == "__main__":
    main()