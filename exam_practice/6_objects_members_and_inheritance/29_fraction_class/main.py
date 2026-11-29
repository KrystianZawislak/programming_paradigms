class Fraction:

    __count = 0

    def __init__(self, numerator, denominator):

        self.numerator = numerator
        self.denominator = denominator
        Fraction.__count += 1

    def __del__(self):
        Fraction.__count -= 1

    @classmethod
    def fromdecimal(cls, decimal):
        char = ''
        string = str(decimal)
        string = string[::-1]
        digits = 0

        for char in string:
            if char == '.':
                break
            digits += 1

        denominator = round(10**digits)
        numerator = round(decimal * denominator)

        result = cls(numerator, denominator)
        result.reduce()

        return result

    @staticmethod
    def count():
        return Fraction.__count

    @staticmethod
    def __gcd(a, b):

        while b != 0:
            remainder = a % b
            a, b = b, remainder
        return a

    @staticmethod
    def __lcm(a, b):

        return (a//(Fraction.__gcd(a,b))) * b
    
    def __add__(self, other):

        common_denominator = Fraction.__lcm(self.denominator, other.denominator)
        my_numerator = (common_denominator // self.denominator) * self.numerator
        other_numerator = (common_denominator // other.denominator) * other.numerator

        result =  Fraction(my_numerator + other_numerator, common_denominator)
        result.reduce()
        return result
    
    def __sub__(self, other):

        common_denominator = Fraction.__lcm(self.denominator, other.denominator)
        my_numerator = (common_denominator // self.denominator) * self.numerator
        other_numerator = (common_denominator // other.denominator) * other.numerator

        result = Fraction(my_numerator - other_numerator, common_denominator)
        result.reduce()
        return result
    
    def __mul__(self, other):

        result =  Fraction(self.numerator * other.numerator, self.denominator * other.denominator)
        result.reduce()
        return result
    
    def __truediv__(self, other):

        result = Fraction(self.numerator * other.denominator, other.numerator * self.denominator)
        result.reduce()
        return result
    
    def reduce(self):

        divisor = self.__gcd(self.numerator, self.denominator)
        self.numerator = self.numerator // divisor
        self.denominator = self.denominator // divisor

    def __str__(self):

        return f"{self.numerator}/{self.denominator}"


def main():

    u1 = Fraction(10, 4)
    u2 = Fraction.fromdecimal(0.375)

    print(u1, u2)
    print(u1 + u2)
    print(u1 - u2)
    print(u1 * u2)
    print(u1 / u2)

    print(u1.count())
    u2 = u1
    print(u2.count())

if __name__ == "__main__":
    main()
