def mean_variance_recursively(array, array_length, total_sum = 0):

    if not array:
        return (total_sum / array_length, 0)
    
    head, *rest = array

    avg, variance =  mean_variance_recursively(rest, array_length, head + total_sum)

    variance += ((abs(avg - head))**2) / array_length

    return (avg, variance)

def main():

    print(mean_variance_recursively([3,3,3,3], 4))
    print(mean_variance_recursively([5,6,7,8,9], 5))

if __name__ == "__main__":
    main()