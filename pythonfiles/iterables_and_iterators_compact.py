from itertools import combinations


def main() -> None:
    _ = int(input().strip())
    letters = input().strip().split()
    k = int(input().strip())

    combos = list(combinations(range(len(letters)), k))
    probability = sum(any(letters[i] == "a" for i in combo) for combo in combos) / len(combos)
    print(probability)


if __name__ == "__main__":
    main()
