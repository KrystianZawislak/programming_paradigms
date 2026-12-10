def primes_smaller_than_number_a(number):
        
    def isPrime(actual_number):

        remainders_from_division = map(lambda divider: actual_number % divider, range(2, actual_number))

        return all(remainders_from_division)
    
    return filter(isPrime, range(2, number))

def primes_smaller_than_number_b(number):

    return filter(lambda suspicious: all(suspicious % divider for divider in range(2, suspicious)), range(2, number))

def main():

    print(list(primes_smaller_than_number_a(30)))
    print(list(primes_smaller_than_number_b(30)))

if __name__ == "__main__":
    main()