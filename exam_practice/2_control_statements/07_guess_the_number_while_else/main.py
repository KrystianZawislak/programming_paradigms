import random

def main():

    random_number = random.randint(1,20)
    attempts = 0

    while attempts < 4:

        guess = int(input(''))

        if guess == random_number:
            print(f"Victory {random_number}")
            break

        if guess < random_number:
            print("Higher")
        elif guess > random_number:
            print("Lower")

        attempts += 1

    else:
        print(f"Defeat {random_number}")

if __name__ == "__main__":
    main()
