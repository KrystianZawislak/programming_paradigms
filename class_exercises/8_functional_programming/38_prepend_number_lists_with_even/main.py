def add_number_if_any_even(number, numbers):

    return map(lambda series: [number] + series, filter(lambda series: any(map(lambda number: number % 2 == 0, series)), numbers))

def main():

    print(list(add_number_if_any_even(7,[[1,2,3], [1,3,5], [2,4,6]])))

if __name__ == "__main__":
    main()