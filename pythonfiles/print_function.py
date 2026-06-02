def main() -> None:
    # Input n: print numbers from 1 to n.
    n = int(input().strip())

    # The challenge wants one continuous string like 123...n.
    for i in range(1, n + 1):
        # end="" keeps printing on the same line.
        print(i, end="")


if __name__ == "__main__":
    # Script entry point.
    main()
