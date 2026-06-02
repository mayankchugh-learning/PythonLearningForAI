def main() -> None:
    # Input n: print squares for i = 0 to n-1.
    n = int(input().strip())

    # range(n) is [0, 1, 2, ..., n-1].
    for i in range(n):
        # Each square is printed on a separate line.
        print(i * i)


if __name__ == "__main__":
    # Standard script entry point.
    main()
