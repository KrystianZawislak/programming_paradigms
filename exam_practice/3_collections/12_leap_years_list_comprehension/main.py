def main():
    
    start_year, end_year = (int(input()) for _ in range(2))

    leap_years = [year for year in range(start_year, end_year + 1) if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)]
    print(leap_years)

if __name__ == "__main__":
    main()