def main():

    digits = {"0":"zero","1":"one","2":"two","3":"three","4":"four","5":"five","6":"six","7":"seven","8":"eight","9":"nine"}

    number = input("")

    number_words = ""

    for digit in number:

        if digit not in digits.keys():
            continue
        
        number_words += digits[digit] + " "
    
    print(number_words)


if __name__ == "__main__":
    main()