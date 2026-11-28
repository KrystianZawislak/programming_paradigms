def main():

    results = []

    for quantity_1 in range(0,51):
        for quantity_2 in range(0,26):
            for quantity_5 in range(0,11):

                if quantity_1 * 1 + quantity_2 * 2 + quantity_5 * 5 == 50:
                    results.append([quantity_1, quantity_2, quantity_5])
            
    print(len(results))

if __name__ == "__main__":
    main()