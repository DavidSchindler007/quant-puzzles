"""
Jane Street Puzzle — April 2026: Can U Dig It?
===============================================
Final instruction decoded from the grid:
    "find the twentieth smallest number with digits totaling twenty-six"

This script:
  1. Generates all positive integers with digit sum == 26, in ascending order
  2. Returns the 20th such number
  3. Prints the first 25 for verification
"""


def digit_sum(n: int) -> int:
    """Return the sum of digits of a positive integer."""
    return sum(int(d) for d in str(n))


def find_nth_with_digit_sum(target_sum: int, n: int) -> int:
    """
    Return the nth smallest positive integer whose digits sum to target_sum.

    Strategy: iterate upward from 1, collect matches.
    For target_sum=26, the smallest candidate is 899 (3 digits),
    so we can start there to avoid unnecessary iteration.
    """
    # Smallest possible number with digit sum 26:
    # 3-digit: 899 (8+9+9=26)
    start = 10 ** (len(str(target_sum)) - 1)  # conservative lower bound
    # Actually just start from 1 for correctness; still fast enough
    start = 1

    results = []
    candidate = start

    while len(results) < n:
        if digit_sum(candidate) == target_sum:
            results.append(candidate)
        candidate += 1

    return results[-1], results


if __name__ == "__main__":
    TARGET_SUM = 26
    TARGET_POSITION = 20

    answer, all_found = find_nth_with_digit_sum(TARGET_SUM, TARGET_POSITION + 5)

    print(f"Puzzle: find the {TARGET_POSITION}th smallest number with digits totaling {TARGET_SUM}")
    print()
    print(f"First {TARGET_POSITION + 5} numbers with digit sum {TARGET_SUM}:")
    for i, num in enumerate(all_found, start=1):
        marker = "  <-- ANSWER" if i == TARGET_POSITION else ""
        print(f"  {i:>3}. {num}{marker}")

    answer = all_found[TARGET_POSITION - 1]
    print()
    print(f"Answer: {answer}")
    print(f"Verification — digit sum of {answer}: {digit_sum(answer)}")
    assert digit_sum(answer) == TARGET_SUM, "Digit sum check failed!"
    print("Assertion passed. ✓")
