def float_range(*args):

    if len(args) == 3 and args[2] != 0:
        start = float(args[0])
        end = float(args[1])
        jump = float(args[2])
    elif len(args) == 2:
        start = float(args[0])
        end = float(args[1])
        jump = 1.0
    elif len(args) == 1:
        start = 0.0
        end = float(args[0])
        jump = 1.0
    else:
        return
    
    if jump > 0:

        while start < end:
            yield round(start, 2)
            start += jump
    
    elif jump < 0:

        while start > end:
            yield round(start, 2)
            start += jump

def main():

    range1 = float_range(0.5, 2.0, 0.4)
    for elem in range1:
        print(elem)

    range2 = float_range(0.5, 1.7, 0.4)
    for elem in range2:
        print(elem)

    range3 = float_range(0.5, 2.0)
    for elem in range3:
        print(elem)

    range4 = float_range(3.5)
    for elem in range4:
        print(elem)

    range5 = float_range(3.0, 0.2, -0.7)
    for elem in range5:
        print(elem)

if __name__ == "__main__":
    main()