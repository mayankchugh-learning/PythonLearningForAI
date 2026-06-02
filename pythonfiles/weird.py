def main() -> None:
    # Input: one integer n.
    n = int(input().strip())

    # Rule 1: odd numbers are always "Weird".
    if n % 2 == 1:
        print("Weird")
    # Rule 2: even numbers in 2..5 are "Not Weird".
    elif 2 <= n <= 5:
        print("Not Weird")
    # Rule 3: even numbers in 6..20 are "Weird".
    elif 6 <= n <= 20:
        print("Weird")
    # Rule 4: even numbers greater than 20 are "Not Weird".
    else:
        print("Not Weird")


if __name__ == "__main__":
    # Run only in direct execution mode.
    main()
