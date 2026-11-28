from time import perf_counter

def time(func):

    def wrapper(*args, **kwargs):
        start = perf_counter()
        result = func(*args, **kwargs)
        end = perf_counter()
        print("time:", end - start)
        return result
    return wrapper

def prime_numbers(n):

    primes = []
    for number in range(2, n + 1):
        for divider in range(2, int(number**(1/2) + 1)):
            if number % divider == 0:
                break
        else:
            primes.append(number)
    
    return primes

prime_numbers = time(prime_numbers)

def sieve(n):

    sieve = [False] + [False] + [True for _ in range(n - 1)]
    for checker in range(2, int(n**(1/2)) + 1):

        if sieve[checker]:

            for deletes in range(checker*checker, n + 1, checker):

                sieve[deletes] = False

    primes = []
    for i, elem in enumerate(sieve):
        if elem:
            primes.append(i)

    return primes

sieve = time(sieve)

def main():

    print(len(prime_numbers(200000)))

    print(len(sieve(200000)))

if __name__ == "__main__":
    main()