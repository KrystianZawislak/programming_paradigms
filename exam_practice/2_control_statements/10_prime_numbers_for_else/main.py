def main():

    for number in range(100, 201):
        
        for divider in range(2, number):
            if number % divider == 0:
                break
        else:
            print(number)

if __name__ == "__main__":
    main()