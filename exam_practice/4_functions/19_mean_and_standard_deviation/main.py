def avg_deviation(x):

    avg = 0
    deviation = 0

    for num in x:
        avg += num
    avg = avg / len(x)

    for num in x: 
        deviation += (num - avg) * (num - avg)
    deviation = (deviation / (len(x) - 1))**(1/2)

    return avg, deviation

def main():

    a1 = [10,10,10]
    avg1, dev1 = avg_deviation(a1)
    print(f"The mean is: {avg1}\nThe standard deviation is: {dev1}")

    a2 = [2,4,4,4,5,5,7,9]
    avg2, dev2 = avg_deviation(a2)
    print(f"The mean is: {avg2}\nThe standard deviation is: {dev2}")


if __name__ == "__main__":
    main()