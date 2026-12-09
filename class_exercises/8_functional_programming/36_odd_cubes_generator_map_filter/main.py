def odd_numbers_to_cubes_generator(numbers):
    
    return (number**3 for number in numbers if number % 2 != 0)

def odd_numbers_to_cubes_map_filter(numbers):

    return map(lambda number: number**3, filter(lambda number: number % 2 != 0, numbers))

def main():

    print(list(odd_numbers_to_cubes_generator([1,2,3,4,5])))
    print(list(odd_numbers_to_cubes_map_filter([1,2,3,4,5])))

if __name__ == "__main__":
    main()