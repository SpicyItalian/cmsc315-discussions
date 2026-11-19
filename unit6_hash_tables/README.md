# Unit 6 Discussion: Dictionaries as Hash Tables

## Overview

This assignment uses Python dictionaries to demonstrate hash table behavior.

## Learning Objectives

- Insert key-value pairs
- Retrieve values efficiently
- Update existing values
- Remove entries
- Understand hashing concepts

## Requirements

1. Create and populate a dictionary.
2. Demonstrate lookup operations.
3. Demonstrate update operations.
4. Demonstrate delete operations.
5. Test edge cases.
6. Create a real-world scenario.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Explain how hash tables behave, what collisions are, and how hash tables can improve efficiency.

### My Reflection

I learned how Python dictionaries stored and retrieved information through
key-value pairs. I used product SKUs as keys and quantities as values, which
made it straightforward to look up a product without scanning every entry.
I also demonstrated how assigning an existing key replaced its value while
assigning a new key increased the dictionary size.

One detail that needed care was distinguishing missing items from products
with zero stock. I used membership checks for that difference. I also used
`get()` and `pop()` with defaults so missing-key operations did not raise
exceptions. Empty-dictionary checks confirmed that those operations remained
safe when no inventory existed.

Hash tables used hashes to locate entries efficiently. Collisions occurred
when different keys competed for the same location, and Python handled them
internally. Lookup, insertion, and deletion were O(1) on average, although
worst-case operations could take O(n).

My warehouse example combined quick SKU lookup with a restock report. The
report still needed to check every quantity, so it took O(n) time. This
showed that using a hash table improved key-based access without making
every operation constant time.
