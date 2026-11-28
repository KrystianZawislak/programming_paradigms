import sys

def wyswietl(*args, end='\n', sep=' '):

    napis = ''
    for arg in args:
        arg = str(arg)
        napis += sep + arg
    napis += end

    napis = napis[len(sep):]

    sys.stdout.write(napis)

def main():

    wyswietl(21, 11, 2026, sep=".")

    cena = 19.99
    wyswietl( "Bilet kosztuje", cena , "zł", [1, 2] )

    for _ in range(5):
        wyswietl( "#", end="" )
    
if __name__ == "__main__":
    main()