from math import inf

class LucasIter:

    def __init__(self, r=inf, counter = 1, last = 2, current = 1):
        self.r = r
        self.last = last
        self.current = current
        self.counter = counter

    def __next__(self):    
            
        if self.counter <= self.r:
            actual = self.last
            self.last, self.current = self.current, self.current + self.last
            self.counter += 1
            return actual
        else:
            raise StopIteration
    
    def __iter__(self):
        return self

def main():

    gen1 = LucasIter(10)
    for _ in range(10):
        print(next(gen1))

    gen2 = LucasIter()
    for _ in range(10):
        print(next(gen2))
    
    for _ in range(10):
        n = next(gen2)
        if n % 3 == 0:
            print(n)

    for _ in range(10):
        n = next(gen2)
        if n % 2 == 0:
            print(n)


if __name__ == "__main__":
    main()