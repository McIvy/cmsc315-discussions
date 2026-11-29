# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

I used a Netflix-style example where each title had a predicted score, and the sorts put the highest scores first.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## How to Run

```bash
python3 unit7_discussion.py
```

Run it from this folder. No extra packages are needed.

## How It Works

This project used two different ways to sort a list. Bubble Sort was the simple one because it compared neighbors and swapped them until the list was in order. Merge Sort was the faster one because it split the list into small pieces and then put them back together in order. Both sorts worked on a copy of the list, so the original data stayed the same. Each item was a title and score pair, and both sorts compared the score with the highest first.

**Bubble Sort**
- Looked at two neighbors at a time.
- Swapped them when the left score was lower than the right score.
- Repeated passes through the list. Each pass moved the lowest remaining score toward the back.
- Stopped early when a full pass made no swaps because the list was already sorted.
- Used a loop inside a loop, so a list of n items took about n times n steps. That made it O(N²).

**Merge Sort**
- Used divide and conquer, which means it divided the list, sorted each half, and combined the halves.
- Split the list in half again and again until each piece had 0 or 1 items.
- A piece with 0 or 1 items was already sorted, so the splitting stopped there.
- Merged the pieces back together by always taking the higher score from the front of each piece.
- Took the left item first when two scores tied, which kept ties in their original order.
- A list could only be halved about log n times, and each round of merging touched every item once. That made it O(N log N).

## Design Approach

- Each recommendation was a title and score tuple with and I typed in the scores.
- Both sorting functions returned a new list and never changed the original, so I could reuse the same data for both sorts.
- Helper functions printed every list the same way, timed the sorts, and showed Bubble Sort pass by pass.
- main() ran in steps. First three datasets, then five edge cases, then a 1,000 title speed test and a summary of checks.

## Edge Cases

| Case | Example | What happened |
|---|---|---|
| Empty list | New user with no history | Both sorts returned an empty list with no errors |
| One item | A single title | Both returned a copy of that one item |
| Ties | Two titles with a 4.5 score | Both kept the original order, so both are stable |
| Already sorted | Scores already high to low | Bubble Sort stopped after one pass. Merge Sort split and merged everything |
| Reverse sorted | Scores low to high | Bubble Sort did the most swaps. Merge Sort stayed steady. |

## Real-World Application

I used the last step of a Netflix-style recommender which was ranking titles by predicted score so best picks showed first. In a real system a machine learning model would make the scores. I typed them in so the focus stayed on sorting. Real platforms also do not sort the whole catalog for every user. They often use a heap O(N log k) to pull out only the top 10 titles, which is faster than a full sort. For the streaming use case I chose Merge Sort. A home screen had to rank many titles quickly for millions of users, and Merge Sort stayed fast as the catalog grew. It was also stable, so titles with the same score kept a steady order. Its two halves could also be sorted separately, so the work could be split across servers. It used extra memory to split and merge, but that was a fair price for the speed.

## Efficiency Comparison

| | Bubble Sort | Merge Sort |
|---|---|---|
| Best case | O(N) with early exit | O(N log N) |
| Average and worst case | O(N²) | O(N log N) |
| Extra memory | O(1) | O(N) |
| Stable | Yes | Yes |
| Best for | Tiny or nearly sorted lists | Large lists |

In my 1,000 title test, Bubble Sort took about 36ms and Merge Sort took about 1.5ms. That was roughly 25x faster on my computer. The exact numbers will change on other computers. Bubble Sort slowed down quickly because its work grew like N * N while Merge Sort grew like n times log N. On the small 7 title lists, Bubble Sort was actually faster because Merge Sort had extra splitting work. Merge Sort pulled ahead as the lists grew.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and constrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.

In this assignment I learned how to build Bubble Sort and Merge Sort from scratch and use them on a Netflix-style list of title and score pairs. I also practiced testing edge cases and comparing Big-O speed. One challenge was keeping tied scores in their original order so the ranking stays predictable. I fixed this by using strict < in Bubble Sort and >= in Merge Sort, then I checked it with a duplicate score test. Comparing the two sorts showed the tradeoffs. Bubble Sort is simple, uses very little extra memory and can finish early on a list that is already sorted. But it gets slow on big lists because it is O(N²). Merge Sort uses extra memory to split and merge, but it stays O(N log N) as the list grows. I would use Bubble Sort only for tiny or nearly sorted lists and Merge Sort when speed and size matter.