def main():

    cubes = [[0 for _ in range(6)] for _ in range(4)]

    number = 1

    for row in range(4):
        for col in range(6):

            cubes[row][col] = number * number * number
            number += 1

    print(cubes)

if __name__ == "__main__":
    main()