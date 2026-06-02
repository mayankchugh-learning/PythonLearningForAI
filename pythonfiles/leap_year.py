def is_leap(year: int) -> bool:
    # Leap-year rule priority:
    # 1) divisible by 400 -> leap year.
    if year % 400 == 0:
        return True
    # 2) divisible by 100 (but not 400) -> not leap year.
    if year % 100 == 0:
        return False
    # 3) divisible by 4 (and not by 100) -> leap year.
    return year % 4 == 0


def main() -> None:
    # Input year, then print True/False.
    year = int(input().strip())
    print(is_leap(year))


if __name__ == "__main__":
    # Run only when executed directly.
    main()
