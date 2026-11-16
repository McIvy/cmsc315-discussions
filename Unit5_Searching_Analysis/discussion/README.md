# Unit 5 Discussion: Search Algorithms

## Overview

This assignment compares linear search and binary search.

In `unit5_discussion.py` I implemented `linear_search` and `binary_search` and tested both inside a structured `main` block. The tests showed how the organization of the data changes which algorithm performs better. I also connected both algorithms to real-world retrieval patterns in agentic AI systems.


## Learning Objectives

- Implement linear search
- Implement binary search
- Compare performance
- Analyze algorithm efficiency

## Requirements

1. Test both algorithms on a small dataset.
2. Test both algorithms on a large dataset.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world search scenario.

## Design Approach
I wrote both functions to take a list and a target and to return the index of the match, or -1 when the target was absent. Using -1 gave every caller one consistent way to detect a miss, since it can never be a valid index. Linear search walked the list index by index and returned the first match. It worked on unsorted data, and its worst case was O(N) because it might have to check every element in the collection.

For binary search, I used an iterative approach with `low` and `high` pointers. On each pass I calculated the midpoint and compared that value to the target. If the midpoint was too small, I moved `low` past it, and if it was too large, I moved `high` below it. Each pass removed half of the remaining search space, which gave O(log₂ N) efficiency, though the input had to be sorted beforehand. The `main` function then ran controlled tests for a small dataset, a large dataset, and several edge cases so I could verify both accuracy and performance.

I also wrote two small helper functions, count_linear_checks and count_binary_checks. They counted how many items each search looked at before stopping, so the comparisons used measured numbers instead of numbers I typed in. I kept them separate so linear_search and binary_search still returned only an index.

## Real-World Application

For my real-world scenario I chose agentic AI retrieval, because it showed both algorithms in practical use. First, a quick comparison with everyday tools. A phone's contact list and an online dictionary are sorted alphabetically, so they can skip ahead the way binary search does. A music library or a folder of unlabeled documents has no useful order, so finding something there means scanning item by item like linear search.

The same choice appears when an AI agent retrieves information. The organization of the data decides the strategy. Raw, unindexed data such as an unsorted API payload gives the agent no signposts, so it has to read items one by one. Strictly ordered or hierarchical data such as a git commit history or a document table of contents lets the agent divide the search space and discard half of it at every step.

This creates a trade-off between preparation time and search speed. Skipping preparation saves effort up front and works well for one-off queries or live data that changes quickly, but the cost shifts to runtime through slower responses and heavy token use. Building structure up front takes effort, but afterward the agent retrieves answers quickly with far fewer tokens, which matters for large knowledge bases that are queried repeatedly.

In the code I turned this scenario into a simulated compliance audit. I created a sorted catalog of 10,000 policy IDs and a second copy in reversed order to act as an unsorted API payload, then searched both for POL-00010. I estimated the cost at 150 tokens per policy read. Linear search had to scan the unsorted payload and found the policy at index 9,989. That took about 1,498,500 tokens. Binary search used the sorted catalog and found it at index 10 after 12 checks which took about 1,800 tokens. Sorting first saved ~1,496,700 tokens.

An enterprise example shows how this plays out over time. A retrieval-augmented generation (RAG) agent that audits training courses and compliance policies can start with a simple linear approach while the dataset is small. As customer catalogs grow, converting the SQL records and PDFs into a connected knowledge graph lets the agent follow targeted relationships instead of scanning every document for every check.

## Small Dataset Testing

I used the sorted list, [10, 20, 30, 40, 50, 60], and searched for 40 which exists and 35 which does not. Both algorithms agreed on each result. Searching for 40 returned index 3 from both and searching for 35 returned -1 from both. On a list this small the speed difference was invisible. This is because linear search needed at most 6 checks and binary search at most 3. This test confirmed accuracy and not performance.

## Large Dataset Testing
I built a sorted list of 100,000 elements and searched for the last value, 99,999, the worst case for linear search. The helper functions measured the work. Linear search needed 100,000 checks to reach the final element and binary search found the same target in 17 checks, which matched the limit because 2¹⁷ = 131,072 is larger than 100,000.

## Edge Cases
I tested three edge cases. With an empty list, linear search skipped its loop and returned -1. Binary search started with low = 0 and high = -1, so low <= high was false right away. It skipped the loop and safely returned -1 without indexing into the list.

With a single-element list, I searched for a target that was present and one that was absent. Both algorithms checked index 0, returned 0 on a match and returned -1 otherwise. This confirmed that low <= high lets binary search check the final remaining element. Finally, I searched for the first and last elements of a five-item list to check for off-by-one errors at  boundaries. In the 10,000-policy audit, linear search read 9,990 records while binary search needed 12 checks.

## Performance Analysis

On the six-item list, linear search needed at most 6 checks and binary search at most 3. On the 100,000-item list, linear search needed up to 100,000 checks while binary search needed 17. Linear search grows in direct proportion to N, while binary search grows with log₂ N. Each time the data doubles it needs only one extra check. Linear search required zero preparation while binary search required sorted data first. The gap between them widens as the dataset grows.

## Why Binary Search Is Faster

Binary search uses the sorted order to discard half of the remaining items on every pass. When the middle element is checked, it is guaranteed to be too small or too large to be the target. Everything on that side of it can be skipped. Linear search learns nothing about the other elements from a failed comparison, so it eliminates only one item per check. That is why 100,000 items take about 17 binary steps and up to 100,000 linear steps.

## When Linear Search Is the Better Choice

Linear search is the better choice when data is small, unsorted or unstructured, or when each item needs to be inspected anyway. A real-world example is an agent that must find a specific customer complaint across recent support tickets. The tickets are not indexed by the user's nuanced phrasing. The agent calls get_tickets(page=1), reads the results from top to bottom and then moves to page=2. Sorting first would cost more than it saves so a linear scan is better.

Other agent patterns follow the same logic. An agent can run grep or regular expressions across raw, unindexed log output. A RAG pipeline can read the top 20 chunks returned by a vector database one at a time to score their relevance. An agent that hits an unfamiliar error can loop through its available tool definitions until one matches.

## When Binary Search Cannot Be Used

Binary search cannot be used when its conditions have not met. The most basic condition is sorted data, because the halving logic only works if a failed comparison tells you which side the target is on. It also needs fast index access. Thus linked lists and data streams do not work since they do not let you jump straight to the midpoint. It cannot help when there is no meaningful ordering, such as searching by semantic meaning instead of an exact sorted key.

Binary search is also a poor fit when the data changes constantly. This is because keeping a sorted structure or index up to date can cost much more than the searches save. The same is true when the search happens only once since sorting the data first would cost more than a single linear scan.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Explain when to use linear versus binary search, including tradeoffs in real-world scenarios.

## Reflection

In this assignment I learned how the organization of data determines which search strategy makes sense. Writing both algorithms showed me that linear search needs no preparation but checks up to N items. Binary search requires sorted data and checks at most ~log₂ N items. On a 100,000 element list, that was 100,000 checks versus 17. My main challenge was getting binary search boundaries right. Using low <= high and moving the boundary past the midpoint was the key. The empty list and single element tests helped me confirm that the loop behaved correctly at the edges. I would use linear search for small, unsorted or constantly changing data, such as paging through unindexed API results. I would use binary search for large sorted or hierarchical data that is searched repeatedly. For example, using binary search for nesting section headings in a PageIndex document tree. The tradeoff is preparation time versus speed. Sorting or indexing costs associated with effort up front but it pays off when many queries follow.