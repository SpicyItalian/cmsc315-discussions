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
    # Work on a copy so the caller can reuse the original unsorted dataset.
    values = lst.copy()

    # Each pass moves the largest remaining value to the end of this range.
    for end in range(len(values) - 1, 0, -1):
        swapped = False
        for index in range(end):
            # Swap only strictly out-of-order neighbors to preserve equal order.
            if values[index] > values[index + 1]:
                values[index], values[index + 1] = values[index + 1], values[index]
                swapped = True

        # A pass with no swaps means the entire list is already sorted.
        if not swapped:
            break

    return values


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
    # Empty and single-item lists are sorted; return a copy even in this case.
    if len(lst) <= 1:
        return lst.copy()

    # Divide into smaller lists until every recursive branch reaches the base case.
    middle = len(lst) // 2
    left = merge_sort(lst[:middle])
    right = merge_sort(lst[middle:])

    # Merge the sorted halves into a new list without changing the input.
    return merge(left, right)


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
    # The two input lists are already sorted by the recursive calls.
    result = []
    left_index = 0
    right_index = 0

    # Take the smaller next value; choose the left one on ties for stability.
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1

    # Once a side is exhausted, its counterpart is already in sorted order.
    result.extend(left[left_index:])
    result.extend(right[right_index:])
    return result


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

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

    print("\n=== DATASET #1 ===")
    print("TODO: Create an unsorted dataset and test both sorting algorithms.")

    # Both algorithms receive the same original list, not each other's result.
    dataset_one = [42, 17, 8, 99, 23, 5, 61, 30]
    print(f"Original list: {dataset_one}")
    bubble_one = bubble_sort(dataset_one)
    merge_one = merge_sort(dataset_one)
    print(f"Bubble Sort: {bubble_one}")
    print(f"Merge Sort:  {merge_one}")
    print(f"Results match: {bubble_one == merge_one}")
    print(f"Original after sorting: {dataset_one}")

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    print("TODO: Create a second dataset and compare sorting results.")

    # Negative numbers and repeated values check more than distinct positives.
    dataset_two = [12, -4, 0, 7, 12, -9, 3]
    print(f"Original list: {dataset_two}")
    bubble_two = bubble_sort(dataset_two)
    merge_two = merge_sort(dataset_two)
    print(f"Bubble Sort: {bubble_two}")
    print(f"Merge Sort:  {merge_two}")
    print(f"Results match: {bubble_two == merge_two}")
    print(f"Original after sorting: {dataset_two}")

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

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    # Include all five suggested boundaries and explain their expected behavior.
    edge_cases = [
        ("Empty list", [], "No values need sorting; both return []."),
        ("Already sorted", [1, 2, 3, 4], "Values stay ordered; Bubble Sort stops after one pass."),
        ("Reverse sorted", [4, 3, 2, 1], "Both reorder the list; Bubble Sort needs all passes."),
        ("Duplicates", [3, 1, 3, 2, 1], "Both keep every occurrence, including repeated values."),
        ("Single element", [7], "The only value stays unchanged in a new list."),
    ]
    for label, values, explanation in edge_cases:
        print(f"{label}: {values}")
        print(f"  Bubble Sort: {bubble_sort(values)}")
        print(f"  Merge Sort:  {merge_sort(values)}")
        print(f"  {explanation}")

    # Real-world example: a teacher sorts scores for an ordered class report.
    print("\n=== STUDENT SCORE SCENARIO ===")
    student_scores = [81, 95, 67, 90, 72, 55, 81]
    print(f"Scores in original entry order: {student_scores}")
    print(f"Bubble Sort score report: {bubble_sort(student_scores)}")
    print(f"Merge Sort score report:  {merge_sort(student_scores)}")
    print(f"Original entry order preserved: {student_scores}")

    # Compare growth rates instead of claiming timings from tiny datasets.
    print("\n=== PERFORMANCE COMPARISON ===")
    print("Bubble Sort: O(n^2) average/worst time; O(n) best time with early stopping.")
    print("Bubble Sort uses O(n) extra space here because it copies the input.")
    print("Merge Sort: O(n log n) time; O(n) peak extra space plus O(log n) recursion.")
    print("Both preserve input order and the relative order of equal elements.")




if __name__ == "__main__":
    main()