"""
=====================================================
UNIT 5 DISCUSSION: SEARCH ALGORITHMS (LINEAR vs BINARY)
=====================================================

INSTRUCTIONS:
In this assignment, you will implement and analyze two
fundamental search algorithms: linear search and binary search.

You will demonstrate your understanding by modifying the
provided code, running experiments on different dataset sizes,
and clearly explaining your results through code comments
and program output.
"""


def linear_search(lst, target):
    """
    TODO (Student):
    Implement a linear search algorithm.

    Requirements:
    - Search the list from beginning to end.
    - Return the index if the target is found.
    - Return -1 if the target is not found.
    - Add comments explaining why linear search
      has O(N) time complexity.
    """
    """
    Performs a linear search on a list to find the target value.

    Args:
        lst (list): The list of elements to search.
        target: The value to find.

    Returns:
        int: The index of target if found, otherwise -1.
    """
    # Time Complexity: O(N).
    # In worst case loop must inspect every single element 1x1.
    for i in range(len(lst)):
        if lst[i] == target:
            return i

    return -1

"""
It takes O(N) time because in the worst case the program has to 
check every single item in the list.
"""


def binary_search(lst, target):
    """
    TODO (Student):
    Implement a binary search algorithm.

    Requirements:
    - Assume the list is already sorted.
    - Repeatedly reduce the search space by half.
    - Return the index if the target is found.
    - Return -1 if the target is not found.
    - Add comments explaining how each iteration
      reduces the search space.
    """
    
    # Time Complexity: O(log N).
    # Initialize pointers to the start and end of the active search space.
    low = 0
    high = len(lst) - 1

    # Moving low or high past the midpoint cuts the search space in half.
    # The list is sorted, the middle item is either too small or too
    #   large and half of the remaining items are eliminated each loop.

    while low <= high:
        # Find the middle index of the current search space.
        mid = (low + high) // 2

        if lst[mid] == target:
            return mid
        elif lst[mid] < target:
            # Target must be in the upper half so discard the left half
            #   cutting the remaining search space in half.
            low = mid + 1
        else:
            # Target must be in the lower half so discard the right half
            #   cutting the remaining search space in half.
            high = mid - 1
        
    # Return -1 if search range runs out.
    return -1    


def count_linear_checks(lst, target):
    # Counts how many items linear search looks at before it stops.
    checks = 0
    for item in lst:
        checks += 1

        if item == target:
            break
    return checks

def count_binary_checks(lst, target):
    # Counts how many middle items binary search looks at before it stops.
    checks = 0
    low = 0
    high = len(lst) - 1
    while low <= high:
        mid = (low + high) // 2
        checks += 1
        if lst[mid] == target:
            break
        elif lst[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return checks


def main():
    print("=== UNIT 5: SEARCH ALGORITHMS ===")

    # ===============================
    # TODO (Student): SMALL DATASET
    # ===============================
    #
    # Requirements:
    # 1. Create a small sorted dataset.
    # 2. Test both linear search and binary search.
    # 3. Search for:
    #    - a value that exists
    #    - a value that does not exist
    # 4. Use comments to clearly explain the results.

    print("\n=== SMALL DATASET TEST ===")
    print("TODO: Create a small dataset and test both searches.")
    small_dataset = [10, 20, 30, 40, 50, 60]

    # Testing search for a value that exists.
    existing_target = 40
    print(f"\nDataset: {small_dataset}")
    print(f"\nSearching for {existing_target}")

    lin_found = linear_search(small_dataset, existing_target)
    bin_found = binary_search(small_dataset, existing_target)
    print(f"  Linear Search index: {lin_found}")
    print(f"  Binary Search index: {bin_found}")
    
    if lin_found == bin_found:
        print(f"\nBoth found {existing_target} at index {lin_found} because it "
        f"is in the list.")
    else:
        print("The two searches disagree, so one of them has a bug.")

    # Testing search for a value that does not exist.
    missing_target = 35
    print(f"\nSearching for {missing_target}")
    print(f"  Linear Search index: {linear_search(small_dataset, missing_target)}")
    print(f"  Binary Search index: {binary_search(small_dataset, missing_target)}")
    print("\nBoth returned -1 because 35 is not in the list.")    


    # ===============================
    # TODO (Student): LARGE DATASET
    # ===============================
    #
    # Requirements:
    # 1. Create a much larger sorted dataset.
    # 2. Test both search algorithms.
    # 3. Compare the results.
    # 4. Use comments to explain why binary search becomes more
    #    efficient as datasets grow larger.

    print("\n=== LARGE DATASET TEST ===")
    print("TODO: Create a larger dataset and compare results.")

    # Create a sorted list of 100,000 elements. 
    large_dataset = list(range(100_000))
    large_target = 99_999

    # Test linear and binary searches.
    lin_res = linear_search(large_dataset, large_target)
    bin_res = binary_search(large_dataset, large_target)

    print(f"\nDataset size: {len(large_dataset)} elements (0 to 99,999)")
    print(f"\nSearching for {large_target}")
    print(f"  Linear Search index: {lin_res}")
    print(f"  Binary Search index: {bin_res}")
    
    lin_checks = count_linear_checks(large_dataset, large_target)
    bin_checks = count_binary_checks(large_dataset, large_target)

    print(f"  Linear Search checks: {lin_checks:,}")
    print(f"  Binary Search checks: {bin_checks}")
    print(
      f"\nComparison: Both return index {lin_res}, but binary search took "
      f"{bin_checks} checks vs. {lin_checks:,} checks."
      )
    print(
      "\nBinary search cut the list in half each time so it needed fewer checks."
      )

    """
    Binary search is much more efficient on large datasets than linear. 
    A linear search O(N) must check every single element in a 100,000-item 
    list to reach the value 99,999. A binary search O(log₂ N) cuts the search 
    space in half on every step. So, with 2¹⁷ = 131,072, binary search can 
    find that with 17, max.
    """

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Single-element list
    # - Value not present
    # - Value at the first position
    # - Value at the last position
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    # Edge Case 1: Empty list.
    # Linear search skips the loop (range(0)) and immediately returns -1.
    # Binary search starts with low=0, high=-1; since low <= high is False,
    #   it skips the while loop and safely returns -1 without crashing.
    empty_list = []
    print("\nEdge case 1. Empty list []")
    print(f"   Linear Search for 10: {linear_search(empty_list, 10)}")
    print(f"   Binary Search for 10: {binary_search(empty_list, 10)}")
    print(
      "   \nBoth returned -1 because an empty list doesn't have anything to find."
      )

    # Edge Case 2: Single-element list with target present and absent.
    # Both algorithms check index 0. If it matches, they return 0
    #   otherwise, they finish and return -1.
    single_list = [42]
    print("\nEdge case 2. Single-element list, 42")
    print(
      f"   Linear Search for 42 (found):     {linear_search(single_list, 42)}"
      )    
    print(
      f"   Binary Search for 42 (found):     {binary_search(single_list, 42)}"
      )
    print(
      f"   Linear Search for 99 (not found): {linear_search(single_list, 99)}"
      )
    print(
      f"   Binary Search for 99 (not found): {binary_search(single_list, 99)}"
      )
    print("   \nBoth found 42 at index 0 and returned -1 for 99, because the list "
    "has only one item."
    )

    # Edge Case 3: Boundary elements in first and last positions.
    # Verifies off-by-one accuracy at index 0 and index len(lst) - 1.
    boundary_list = [5, 15, 25, 35, 45]
    print(f"\nEdge case 3. Boundary elements in {boundary_list}")
    print(
      f"   First element, 5  -->  Linear: {linear_search(boundary_list, 5)}, "
      f" Binary: {binary_search(boundary_list, 5)}"
      )
    print(
      f"   Last element, 45  -->  Linear: {linear_search(boundary_list, 45)}, "
      f"Binary: {binary_search(boundary_list, 45)}")
    print("   \nBoth found the first and last items so the edges work.")

    # ===============================
    # REAL-WORLD SCENARIO: AGENTIC AI RETRIEVAL
    # ===============================
    #
    # Applies linear and binary search to an enterprise RAG compliance agent.
    # This agent audits 10,000 policy records unindexed API payload in comparison 
    #   to sorted catalog.

    print("\n=== REAL-WORLD SCENARIO: AGENTIC RAG COMPLIANCE AUDIT ===")

    # Create a sorted catalog of 10,000 compliance policies.
    catalog_size = 10_000
    sorted_catalog = [f"POL-{i:05d}" for i in range(catalog_size)]

    # Simulate an unsorted raw API payload.
    raw_api_payload = list(reversed(sorted_catalog))
    target_policy = "POL-00010"

    # Run both searches using your existing functions.
    lin_idx = linear_search(raw_api_payload, target_policy)
    bin_idx = binary_search(sorted_catalog, target_policy)

    # Calculate simulated LLM token cost.
    tokens_per_read = 150
    lin_tokens = (lin_idx + 1) * tokens_per_read
    bin_checks_policy = count_binary_checks(sorted_catalog, target_policy)
    bin_tokens = bin_checks_policy * tokens_per_read
    #bin_tokens = 14 * tokens_per_read 

    print(f"Auditing {catalog_size:,} policies for '{target_policy}'")
    print("\nLinear")
    print(
      f"  Unsorted API Payload:    Found at index {lin_idx:,} || "
      f"~{lin_tokens:,} tokens used"
      )
    print("\nBinary")
    print(
      f"  Indexed Catalog:         Found at index {bin_idx:,} || ~{bin_tokens:,} "
      f"tokens used"
      )
    print(
      f"  Token Savings:           {lin_tokens - bin_tokens:,} fewer tokens via "
      f"structured indexing"
      )
    print("\n")

    """
    In an agentic RAG compliance workflow, skipping data preparation forces the
    agent to scan an unsorted API payload linearly—consuming ~1.5M tokens just
    to locate a single policy near the end. Sorting and indexing the catalog up
    front allows binary/tree retrieval to isolate the exact policy in at most
    14 checks (~2,100 tokens), dramatically reducing runtime latency and cost.
    """

if __name__ == "__main__":
    main()