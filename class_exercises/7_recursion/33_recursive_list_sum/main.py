#skonczone
def sum_recursive_classic(array_or_tuple):

    match array_or_tuple:

        case [] | (): return None

        case [only]: return only

        case (head, *rest): return head + sum_recursive_classic(rest)

def sum_recursive_caudally(array_or_tuple, total_sum = 0):

    if not array_or_tuple:
        return total_sum
    
    head, *rest = array_or_tuple

    return sum_recursive_caudally(rest, head + total_sum)
    
def main():

    print(sum_recursive_classic((1,2,3,4,5)))
    print(sum_recursive_classic([]))

    print(sum_recursive_caudally((1,2,3,4,5)))
    print(sum_recursive_caudally([]))

if __name__ == "__main__":
    main()