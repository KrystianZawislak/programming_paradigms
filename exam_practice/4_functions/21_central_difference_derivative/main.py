import math

def derivative(func, x, h=0.001):
    return (func(x + h) - func(x - h)) / (2*h)

def x_third_power(x):
    return x*x*x

def main():

    print(derivative(math.cos, 0))
    print(derivative(math.cos, math.pi/2))
    print(derivative(x_third_power, 2, 0.0001))

if __name__ == "__main__":
    main()

