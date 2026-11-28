# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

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

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and constrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.

### My Reflection

I learned how two sorting algorithms could produce the same result through
different approaches. Bubble Sort repeatedly compared neighboring values and
swapped them when needed. Merge Sort divided the list into smaller halves,
sorted each half recursively, and merged the results.

The merge step needed the most care because I had to track positions in two
lists and keep any values left after one side ran out. I chose the left value
when values were equal, which preserved their relative order. I also made
both algorithms return new lists so the original data could be reused.

Testing empty, single-element, sorted, reverse-sorted, and duplicate-filled
lists helped me check the boundaries. My student-score example showed why
repeated scores needed to remain in the sorted report.

Bubble Sort was easier to follow, but its average and worst-case running
time grew quadratically. Early stopping helped when the data was already
sorted. Merge Sort took O(n log n) time and was better suited to larger
unsorted datasets, though it required additional memory. These differences
showed why algorithm choice depended on input size, existing order, and
available memory.
