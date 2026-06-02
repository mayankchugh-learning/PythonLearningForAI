def main() -> None:
    # Input: two integers on separate lines.
    a = int(input().strip())
    b = int(input().strip())

    # Output line 1: sum
    print(a + b)
    # Output line 2: difference (first - second)
    print(a - b)
    # Output line 3: product
    print(a * b)


if __name__ == "__main__":
    # Run only for direct execution (not when imported).
    main()
