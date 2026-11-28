def to_num(string):

    words_to_num = {"sixty":60,"seventy":70,"eighty":80,"ninety":90,"one":1,"two":2,"three":3,"four":4,"five":5,"six":6,"seven":7,"eight":8,"nine":9}

    if " " in string:
        tens, unity = string.split()
        number = words_to_num[tens] + words_to_num[unity]
    else:
        number = words_to_num[string]
    
    return number

def main():

    print(to_num("seventy three"))
    print(to_num("seventy"))
    print(to_num("three"))

if __name__ == "__main__":
    main()