from time import perf_counter

def fibo_elem_by_index_recursive(index):

    if index == 1 or index == 2:
        return 1
    elif index <= 0:
        return None

    return fibo_elem_by_index_recursive(index-1) + fibo_elem_by_index_recursive(index-2)

def fibo_elem_by_index_caudally(index, last = 1, current = 1):

    if index == 1 or index == 2:
        return current
    elif index <= 0:
        return None

    return fibo_elem_by_index_caudally(index-1, current, last + current)

def main():

    start = perf_counter()
    print(fibo_elem_by_index_recursive(38))
    end = perf_counter()
    print(f"{end - start:.6f}")

    start = perf_counter()
    print(fibo_elem_by_index_recursive(39))
    end = perf_counter()
    print(f"{end - start:.6f}")

    start = perf_counter()
    print(fibo_elem_by_index_recursive(40))
    end = perf_counter()
    print(f"{end - start:.6f}")

    start = perf_counter()
    print(fibo_elem_by_index_caudally(900))
    end = perf_counter()
    print(f"{end - start:.6f}")

if __name__ == "__main__":
    main()   