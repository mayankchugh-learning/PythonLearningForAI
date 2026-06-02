def main() -> None:
    # Input: one integer n.
    n = int(input().strip())

    # Rule 1: odd numbers are always "Weird".
    if n % 2 == 1:
        print("Weird")
    # range(2, 6) means 2..5.
    elif n in range(2, 6):
        print("Not Weird")
    # range(6, 21) means 6..20.
    elif n in range(6, 21):
        print("Weird")
    # Otherwise (even and > 20), print "Not Weird".
    else:
        print("Not Weird")


if __name__ == "__main__":
    # Script entry point.
    main()
