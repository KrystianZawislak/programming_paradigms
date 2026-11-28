def main():

    list_of_tuples = [(2,9),(4,11),(6,13),(8,15),(10,17)]
    #sums = [x + y for x,y in list_of_tuples]

    sums = []
    for x, y in list_of_tuples:
        sums.append(x+y)
    print(sums)


if __name__ == "__main__":
    main()