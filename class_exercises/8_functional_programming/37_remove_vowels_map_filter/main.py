def delete_vowels(writings):
    
    return map(lambda word:"".join(filter(lambda char: char not in "aeouiy", word)), writings)
    
def main():
    
    print(list(delete_vowels(["ala", "ma", "kota"])))
    
if __name__ == "__main__":
    main()