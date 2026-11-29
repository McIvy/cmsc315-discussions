"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""

import math
import random
import time


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Make a shallow copy to not mutate the caller's original catalog list.
    items = list(lst)
    n = len(items)

    # The outer loop makes up to N passes. Each pass runs the inner loop over
    #   up to N items. Loops inside loops mean about N * N comparisons, which
    #   is why Bubble Sort is O(N²) and slows down fast on big lists.
    # Pass 1 makes n - 1 comparisons, pass 2 makes n - 2, and so on.
    # Adding those up gives n(n - 1) / 2 comparisons, which grows like n squared.

    # Each outer pass places the next-lowest score into its final spot at the end.
    for i in range(n):
        swapped = False

        # Shrink the inner loop by 'i' since the last 'i' items are already ranked.
        for j in range(0, n - i - 1):

            # Index 1 holds the predicted score; swap if the left score is lower.
            if items[j][1] < items[j + 1][1]:
                items[j], items[j + 1] = items[j + 1], items[j]
                swapped = True

        # If no swaps happened on this pass, the list is already sorted.
        if not swapped:
            break

    return items

    # Ranks title and score then pairs in descending order so top, predicted titles appear 
    # first. A swapped flag enables an early exit on zero-swap passes, achieving O(N) 
    # best-case time on pre-ranked feeds, while strict < comparison on scores index 1 and 
    # prevents swapping ties to preserve stability.      


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """

    # This is divide and conquer. Divide the list in half, conquer each half by
    #   sorting it with this same function, then combine the halves with merge().
    # A list can only be halved about log n times and each level of merging
    #   touches every item once, so the total work is about n times log n.

    # Base case is 0 or 1 title already sorted then return a copy for consistency.
    if len(lst) <= 1:
        return list(lst)

    # Split the list into left and right halves at the midpoint.
    mid = len(lst) // 2
    left_half = merge_sort(lst[:mid])
    right_half = merge_sort(lst[mid:])

    # Combine the two sorted halves back together.
    return merge(left_half, right_half)

"""
Recursively splits the catalog list in half until reaching 0 or 1 items base case, 
then merges halves in descending score order. Guarantees O(N log N) time even on 
large catalogs, while using O(N) extra space.
"""


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    
    result = []
    i = 0  # Pointer for the left half
    j = 0  # Pointer for the right half

    # Pick whichever front item has the higher predicted score at index 1.
    while i < len(left) and j < len(right):
        if left[i][1] >= right[j][1]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Append any leftover titles from whichever half still has items.
    result.extend(left[i:])
    result.extend(right[j:])

    return result

"""
Uses >= when comparing left vs. right scores at index 1 so that if two titles tie,
the title from the left half comes first, preserving stability.
"""


def display_recommendations(label, catalog):
    """Helper function to print a ranked list of (title, score) pairs cleanly."""
    print(f"{label}:")
    if not catalog:
        print("  [] (Empty feed)")
        return
    for rank, (title, score) in enumerate(catalog, start=1):
        print(f"  {rank}. {title} (Score: {score})")


def average_time_ms(sort_function, data, repeats=2000):
    """Time a sort many times, since one run on a tiny list is too fast to measure."""
    start = time.perf_counter()
    for _ in range(repeats):
        sort_function(data)
    return (time.perf_counter() - start) * 1000 / repeats


def show_bubble_passes(lst):
    """Teaching demo that prints the scores after every Bubble Sort pass."""
    items = list(lst)
    for i in range(len(items)):
        swaps = 0
        for j in range(len(items) - i - 1):
            if items[j][1] < items[j + 1][1]:
                items[j], items[j + 1] = items[j + 1], items[j]
                swaps += 1
        print(f"  Pass {i + 1}: {[score for _, score in items]} ({swaps} swaps)")
        if swaps == 0:
            break


def main():
    print("\n\n=== UNIT 7: SORTING ALGORITHMS ===")
    print("Scores are predicted ratings out of 5. A higher score means a better match.\n")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("=== DATASET #1 (DS1) ===")
    print("TODO: Create an unsorted dataset and test both sorting algorithms.\n")

    # Hardcoded title and predicted_score pairs for a user's candidate catalog slice.
    dataset_1 = [
        ("Stranger Things", 4.2),
        ("The Crown", 3.1),
        ("Arcane", 4.9),
        ("Planet Earth", 3.8),
        ("Dark", 4.6),
        ("Wednesday", 2.9),
        ("Severance", 4.7),
        ("Chef's Table", 3.5),
    ]

    display_recommendations("DS1 Before Sorting", dataset_1)

    bubble_sorted_1 = bubble_sort(dataset_1)
    merge_sorted_1 = merge_sort(dataset_1)

    print("\nBubble Sort compares neighbors and swaps them when the left score is lower.")
    display_recommendations(
        "Bubble Sort Result DS1 (Highest Score First)", bubble_sorted_1
        )
    print("\nMerge Sort splits the list in halves, sorts each half, then merges them.")
    display_recommendations(
        "Merge Sort Result DS1 (Highest Score First)", merge_sorted_1
        )
    print(
        f"\nDo Bubble Sort and Merge Sort produce identical rankings? '"
        f"{bubble_sorted_1 == merge_sorted_1}'"
        )
    expected_1 = sorted(dataset_1, key=lambda pair: pair[1], reverse=True)
    print(f"Both match Python's built-in sorted()? "
          f"{bubble_sorted_1 == expected_1 and merge_sorted_1 == expected_1}")


    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n\n=== DATASET #2 (DS2)===")
    print("TODO: Create a second dataset and compare sorting results.\n")

    # Second distinct catalog slice with different titles and scores.
    dataset_2 = [
        ("Inception", 4.8),
        ("The Office", 4.1),
        ("Dune", 4.5),
        ("Interstellar", 4.9),
        ("Toy Story", 3.6),
        ("Spider-Verse", 4.7),
        ("Gladiator", 3.9),
    ]

    display_recommendations("DS2 Before Sorting", dataset_2)

    bubble_sorted_2 = bubble_sort(dataset_2)
    merge_sorted_2 = merge_sort(dataset_2)

    display_recommendations("\nBubble Sort Result DS2 (Highest Score First)", bubble_sorted_2)
    display_recommendations("\nMerge Sort Result DS2 (Highest Score First)", merge_sorted_2)
    print(
        f"\nDo Bubble Sort and Merge Sort produce identical rankings? '"
        f"{bubble_sorted_2 == merge_sorted_2}'"
        )
    expected_2 = sorted(dataset_2, key=lambda pair: pair[1], reverse=True)
    print(f"Both match Python's built-in sorted()? "
          f"{bubble_sorted_2 == expected_2 and merge_sorted_2 == expected_2}")

    # ===============================
    # DATASET #3 (EXTRA) MOSTLY SORTED LIST
    # ===============================
    print("\n\n=== DATASET #3 (DS3) MOSTLY SORTED ===")
    print("Like a popularity feed where most titles are already in order.\n")

    dataset_3 = [
        ("Top Hit", 4.9),
        ("Fan Favorite", 4.7),
        ("Crowd Pleaser", 4.5),
        ("Sleeper Hit", 3.2),
        ("Solid Pick", 4.0),
        ("Hidden Gem", 3.8),
        ("Filler", 2.6),
    ]

    display_recommendations("DS3 Before Sorting", dataset_3)

    bubble_sorted_3 = bubble_sort(dataset_3)
    merge_sorted_3 = merge_sort(dataset_3)
    print(f"\nDo both sorts produce identical rankings? {bubble_sorted_3 == merge_sorted_3}")

    print("\nBubble Sort pass by pass on DS3")
    show_bubble_passes(dataset_3)

    print("\nAverage time per sort over 2,000 runs")
    for name, data in (("DS2 random order", dataset_2), ("DS3 mostly sorted", dataset_3)):
        print(f"  {name} Bubble Sort {average_time_ms(bubble_sort, data):.4f} ms, "
              f"Merge Sort {average_time_ms(merge_sort, data):.4f} ms")
    print("On tiny lists Bubble Sort can win. Merge Sort pulls ahead as lists grow.")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    # Edge Case 1: Empty list for new user with no watch history.
    empty_catalog = []
    print("\n[Edge Case 1: Empty List for New User with No History]")
    print("  Bubble Sort:", bubble_sort(empty_catalog))
    print("  Merge Sort: ", merge_sort(empty_catalog))
    print("\nBoth safely return an empty list without index errors.")

    # Edge Case 2: Single-element list with only one title matches a strict filter.
    single_catalog = [("The Matrix", 4.8)]
    print("\n\n[Edge Case 2: Single-Element List for One-Title Catalog]")
    print("  Bubble Sort:", bubble_sort(single_catalog))
    print("  Merge Sort: ", merge_sort(single_catalog))
    print(
        "\nNothing to compare as both return a single item copy "
        "immediately."
        )

    # Edge Case 3: Duplicate scores for stability test.
    duplicate_scores = [
        ("Title A (1st)", 4.5),
        ("Title B", 4.9),
        ("Title C (2nd)", 4.5),
        ("Title D", 3.2),
    ]

    print("\n\n[Edge Case 3: Duplicate Predicted Scores Stability Test]")
    display_recommendations("\nOriginal with Tied 4.5 Scores", duplicate_scores)
    display_recommendations("\nBubble Sort", bubble_sort(duplicate_scores))
    display_recommendations("\nMerge Sort", merge_sort(duplicate_scores))
    print("\nBoth keep Title A (1st) ahead of Title C (2nd) because strict < in Bubble Sort and >= in")
    print("   Merge Sort preserve original order (stability).")

    # Edge Case 4: Already sorted list, best case 
    already_ranked = [
        ("Top Pick", 5.0),
        ("Second Pick", 4.4),
        ("Third Pick", 3.7),
        ("Fourth Pick", 2.5),
    ]

    print("\n\n[Edge Case 4: Early Exit of Already Sorted List]\n")
    print("  Bubble Sort:", bubble_sort(already_ranked))
    print("  Merge Sort: ", merge_sort(already_ranked))
    print("\nBubble Sort makes a pass and sees zero swaps then exits early in O(N). Merge Sort still splits")
    print(" and merges all halves in O(N log N).\n\n")

    # Edge Case 5: Reverse-sorted list, worst-case  
    reverse_ranked = [
        ("Lowest Pick", 2.1),
        ("Low-Mid Pick", 3.0),
        ("High-Mid Pick", 4.1),
        ("Highest Pick", 4.9),
    ]

    print("[Edge Case 5: Reverse-Sorted List, Worst Case]")
    display_recommendations(
        "\nOriginal Reverse-Ranked Catalog", reverse_ranked
        )
    display_recommendations("\nBubble Sort Result", bubble_sort(reverse_ranked))
    display_recommendations("\nMerge Sort Result", merge_sort(reverse_ranked))
    print("\nSince scores arrive low to high every adjacent pair is out of order. Bubble Sort ")
    print("  performs N * (N-1) / 2 swaps in O(N²) time, while Merge Sort still runs in steady ")
    print("  O(N log N) time.\n")


    # ===============================
    # SCALABILITY / SPEED BENCHMARK (1,000 TITLES)
    # ===============================

    print("\n=== SCALABILITY BENCHMARK: 1,000 TITLE CATALOG ===")
    random.seed(42)  
    large_catalog = [(f"Title #{i}", round(random.uniform(1.0, 5.0), 2)) for i in range(1000)]

    # Time Bubble Sort on 1,000 titles
    start_time = time.perf_counter()
    bubble_large = bubble_sort(large_catalog)
    bubble_ms = (time.perf_counter() - start_time) * 1000

    # Time Merge Sort on the exact same 1,000 titles
    start_time = time.perf_counter()
    merge_large = merge_sort(large_catalog)
    merge_ms = (time.perf_counter() - start_time) * 1000

    display_recommendations("\nTop 5 Picks from 1,000-Title Catalog", merge_large[:5])

    print(f"\nBubble Sort (1,000 titles): {bubble_ms:.2f} ms")
    print(f"Merge Sort  (1,000 titles): {merge_ms:.2f} ms")
    print(f"\nSpeedup: Merge Sort was roughly {bubble_ms / merge_ms:.1f}x faster on 1,000 titles in this run.")
    print(f"\nResults match identically? {bubble_large == merge_large}")

    n = len(large_catalog)
    print(f"\nWorst case steps for {n:,} titles")
    print(f"  Bubble Sort (n x (n - 1) / 2) {n * (n - 1) // 2:,}")
    print(f"  Merge Sort (about n x log2 n) {int(n * math.log2(n)):,}")

    checks = {
        "DS1 sorts match": bubble_sorted_1 == merge_sorted_1,
        "DS2 sorts match": bubble_sorted_2 == merge_sorted_2,
        "DS3 sorts match": bubble_sorted_3 == merge_sorted_3,
        "1,000 title sorts match": bubble_large == merge_large,
        "DS1 matches built-in sorted()": bubble_sorted_1 == expected_1 and merge_sorted_1 == expected_1,
        "DS2 matches built-in sorted()": bubble_sorted_2 == expected_2 and merge_sorted_2 == expected_2,
    }

    print("\n=== SUMMARY OF CHECKS ===")
    for name, passed in checks.items():
        print(f"  {'PASS' if passed else 'FAIL'}  {name}")


if __name__ == "__main__":
    main()