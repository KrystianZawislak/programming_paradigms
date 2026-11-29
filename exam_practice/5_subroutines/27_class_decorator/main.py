class ChangeSpace:

    def __init__(self, func):
        self.func = func

    def __call__(self, *args, **kwargs):
        result = self.func(*args, **kwargs)
        result = result.replace(" ", '_')
        return result


@ChangeSpace
def numer_slownie(number):

    digits = {"0":"zero","1":"one","2":"two","3":"three","4":"four","5":"five","6":"six","7":"seven","8":"eight","9":"nine"}

    number_words = ""

    for digit in number:

        if digit not in digits.keys():
            continue
        
        number_words += digits[digit] + " "
    
    return number_words

def wyswietl(*args, end='\n', sep=' '):

    napis = ''
    for arg in args:
        arg = str(arg)
        napis += sep + arg
    napis += end

    napis = napis[len(sep):]

    return napis

wyswietl = ChangeSpace(wyswietl)

def main():

    print(numer_slownie("2026"))

    print(wyswietl("Paradygmaty", "programowania", "są", "super"))



if __name__ == "__main__":
    main()