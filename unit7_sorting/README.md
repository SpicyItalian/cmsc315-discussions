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


I compared Bubble Sort and Merge Sort using a streaming recommendation
scenario. I sorted invented content ratings from highest to lowest and kept
the original order of titles with equal ratings. Bubble Sort preserved ties
by swapping only out-of-order neighbors, while Merge Sort selected the left
item first when ratings matched.

Merge Sort scaled better because its O(n log n) time grew more slowly than
Bubble Sort's O(n^2) average and worst-case time. I would choose Merge Sort
for large random recommendation lists. Bubble Sort was easy to follow and
could stop early on an already sorted personal playlist, but partially sorted
data did not guarantee a quick result.

The main tradeoff was memory. Merge Sort needed extra lists, while an in-place
Bubble Sort could use less memory. My Bubble Sort still copied its input to
meet the assignment requirements.

Merge Sort also offered parallelization potential because separate workers
could sort different partitions. However, transferring data and merging
results added overhead. Maintaining stable ties across servers would require
a consistent original order. My program demonstrated sequential sorting;
it did not measure distributed performance.
