from itertools import combinations


def main() -> None:
    # Read N (length of the list). We do not need N directly because
    # we can use the actual input list length, but it is part of the format.
    _ = int(input().strip())

    # Read list items (lowercase letters), e.g. ["a", "a", "c", "d"].
    letters = input().strip().split()

    # Number of indices to choose for each combination.
    k = int(input().strip())

    # Generate all index-combinations of size k (0-based indexing here).
    index_combinations = list(combinations(range(len(letters)), k))

    # Count how many combinations contain at least one index whose letter is 'a'.
    favorable = 0
    for combo in index_combinations:
        if any(letters[idx] == "a" for idx in combo):
            favorable += 1

    # Probability = favorable outcomes / total outcomes.
    probability = favorable / len(index_combinations)
    print(probability)


if __name__ == "__main__":
    # Standard script entry point.
    main()
