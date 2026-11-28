import math

def bisec(f, x1, x2, eps = 0.0001):

    center = (x1+x2)/2
    while abs(f(center)) > eps and abs(x2-x1) > eps:
        center = (x1+x2)/2

        if f(x1) * f(center) < 0:
            x2 = center
        else:
            x1 = center

    return center
    
def polynomial(x):
    return x**3 - x - 2

def main():

    print(bisec(math.cos, 0, 3))
    print(bisec(polynomial, -5, 5))

if __name__ == "__main__":
    main()