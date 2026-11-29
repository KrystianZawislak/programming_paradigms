class Matrix:

    def __init__(self, matrix, val = 0):

        if isinstance(matrix, tuple):
            rows, cols = matrix
            self.__matrix = [[val for _ in range(cols)] for _ in range(rows)]
        else:
            self.__matrix = matrix

    def __call__(self, a, b):

        vertical, horizontal = a, b
        return self.__matrix[vertical][horizontal]
    
    def __getitem__(self, tuple_or_int):

        if isinstance(tuple_or_int, tuple):
            vertical, horizontal = tuple_or_int
            return self.__matrix[vertical][horizontal]
        elif isinstance(tuple_or_int, int):
            return self.__matrix[tuple_or_int]

    def __setitem__(self, key, value):
        raise TypeError
        
    def __str__(self):
        result = ""
        for i in range(len(self.__matrix)):
            result += '|'
            for elem in self.__matrix[i]:
                result += f"{elem:2} "
            result += "|\n"
        return result
    
def main():

    m1 = Matrix([[2, -1],
                 [0,  4],
                 [3,  1]])
    print(m1)

    m2 = Matrix((3,2), 2)
    print(m2)

    m3 = Matrix((3,2), 0)
    print(m3)

    for a in range(3):
        for b in range(2):
            m3[a][b] = m1(a,b) - m2[a,b]

    print(m3)


if __name__ == "__main__":
    main()