def main() -> None:
    # Input: numerator a and denominator b.
    a = int(input().strip())
    b = int(input().strip())

    # Output line 1: integer division result (floor for ints).
    print(a // b)
    # Output line 2: floating-point division result.
    print(a / b)


if __name__ == "__main__":
    # Run only when file is executed directly.
    main()
