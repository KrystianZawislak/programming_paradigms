def main():

    roman_to_arab = {"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
    roman_pairs_to_arab = {"IV":4,"IX":9,"XL":40,"XC":90,"CD":400,"CM":900}

    roman_number = input()
    arab_number = 0

    index = 0
    while index <= len(roman_number) - 2:

        roman_pair_sliced_from_certain_index = roman_number[index:index+2]
        roman_sliced_from_certain_index = roman_number[index]

        if roman_pair_sliced_from_certain_index in roman_pairs_to_arab.keys():

            arab_number += roman_pairs_to_arab[roman_pair_sliced_from_certain_index]
            index += 2

        else:

            arab_number += roman_to_arab[roman_sliced_from_certain_index]
            index += 1

    if roman_number[-2:] not in roman_pairs_to_arab:
        arab_number += roman_to_arab[roman_number[-1]]

    print(arab_number)


if __name__ == "__main__":
    main()