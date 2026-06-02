def fizz_buzz(n: int) -> None:
    # Print FizzBuzz output from 1 through n.
    for i in range(1, n + 1):
        # Check 3 and 5 first to avoid printing only "Fizz" or "Buzz".
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        # Multiples of 3 only.
        elif i % 3 == 0:
            print("Fizz")
        # Multiples of 5 only.
        elif i % 5 == 0:
            print("Buzz")
        # Non-multiples print the number itself.
        else:
            print(i)


def main() -> None:
    # Read n and delegate to fizz_buzz.
    n = int(input().strip())
    fizz_buzz(n)


if __name__ == "__main__":
    # Run only when this script is executed directly.
    main()
