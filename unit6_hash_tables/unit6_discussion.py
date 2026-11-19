"""
====================================================
UNIT 6 DISCUSSION: Python Dictionaries as Hash Tables
====================================================

INSTRUCTIONS:
In this activity, you will work with Python dictionaries
to simulate the behavior of a hash table.

You will modify the provided starter code to demonstrate
common operations and explain key concepts.

Follow all TODO prompts in the code and ensure your output
clearly communicates what your program is doing at each step.

----------------------------------------------------
"""


def main():
    print("=== UNIT 6: DICTIONARIES AS HASH TABLES ===")

    # ===============================
    # TODO (Student): CREATE A HASH TABLE
    # ===============================
    #
    # Requirements:
    # 1. Create an empty dictionary.
    # 2. Add at least 5 key-value pairs.
    # 3. Add comments explaining how a dictionary
    #    behaves like a hash table.
    # 4. Display the contents of the dictionary.


    print("\n=== INSERT OPERATIONS ===")
    print("TODO: Create a dictionary and add multiple key-value pairs.")

    # A dictionary maps each unique SKU key to its current inventory quantity.
    # Python uses hashes to locate entries, with key equality identifying a match.
    # Different keys can collide; the dictionary handles collisions internally.
    # Lookup, insertion, and deletion take O(1) time on average, not guaranteed.
    inventory = {}
    inventory["P100"] = 15
    inventory["P200"] = 9
    inventory["P300"] = 24
    inventory["P400"] = 0
    inventory["P500"] = 6
    print(f"Initial inventory: {inventory}")
    print(f"Distinct SKUs stored: {len(inventory)}")

    # ===============================
    # TODO (Student): LOOKUP OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Retrieve at least two existing keys.
    # 2. Clearly display the lookup results.
    # 3. Add meaningful comments to explain how the lookup works.

    print("\n=== LOOKUP OPERATIONS ===")
    print("TODO: Demonstrate successful key lookups.")

    # Direct indexed lookup retrieves quantities for keys known to exist.
    # This avoids scanning every inventory item for each SKU lookup.
    print(f"P100 quantity: {inventory['P100']}")
    print(f"P300 quantity: {inventory['P300']}")

    # ===============================
    # TODO (Student): UPDATE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Update the value associated with an existing key.
    # 2. Display the dictionary before and after the update.
    # 3. Use comments to explain what happens when an existing key is assigned
    #    a new value.

    print("\n=== UPDATE OPERATIONS ===")
    print("TODO: Demonstrate updating an existing key.")

    # Assigning an existing key replaces its value without creating another key.
    print(f"Before updating P100: {inventory}")
    size_before_update = len(inventory)
    inventory["P100"] = 20
    print(f"After updating P100 to 20: {inventory}")
    print(f"SKU count before and after update: {size_before_update}, {len(inventory)}")

    # ===============================
    # TODO (Student): DELETE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Delete at least one key-value pair.
    # 2. Display the dictionary before and after deletion.
    # 3. Use comments to explain what happens when a key is removed.

    print("\n=== DELETE OPERATIONS ===")
    print("TODO: Demonstrate deleting a key-value pair.")

    # Removing an existing key removes its associated quantity as well.
    print(f"Before deleting P200: {inventory}")
    del inventory["P200"]
    print(f"After deleting P200: {inventory}")
    print(f"P200 still exists: {'P200' in inventory}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Lookup a missing key
    # - Delete a missing key safely
    # - Update a missing key
    # - Use an empty dictionary
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASES ===")
    print("TODO: Demonstrate and explain edge cases.")

    # get() returns None for a missing key instead of raising KeyError.
    missing_quantity = inventory.get("P999")
    print(f"Lookup missing P999: {missing_quantity} (None means missing here)")

    # Supplying a default to pop() safely handles deletion of a missing SKU.
    size_before_missing_removal = len(inventory)
    missing_removal = inventory.pop("P999", None)
    print(f"Delete missing P999: {missing_removal}; inventory unchanged: {inventory}")
    print(f"SKU count unchanged: {len(inventory) == size_before_missing_removal}")

    # Assigning a missing key inserts it rather than updating a previous entry.
    size_before_new_key = len(inventory)
    inventory["P600"] = 12
    print(f"Assigned new P600: {inventory}")
    print(f"SKU count before and after new key: {size_before_new_key}, {len(inventory)}")

    # Empty dictionaries also support safe lookups and removals with defaults.
    empty_inventory = {}
    print(f"Empty inventory lookup: {empty_inventory.get('P100')}")
    print(f"Empty inventory removal: {empty_inventory.pop('P100', None)}")
    print(f"Empty inventory size: {len(empty_inventory)}")

    # Zero stock is a valid quantity, so test key membership rather than truthiness.
    print(f"P400 exists: {'P400' in inventory}; quantity: {inventory.get('P400')}")

    # Real-world scenario: report products that need restocking below 10 units.
    print("\n=== WAREHOUSE RESTOCK SCENARIO ===")
    reorder_threshold = 10
    low_stock = []
    for sku, quantity in inventory.items():
        if quantity < reorder_threshold:
            low_stock.append(sku)
            print(f"Reorder {sku}: {quantity} units remaining")
    print(f"SKUs below {reorder_threshold} units: {low_stock}")
    # Scanning all entries takes O(n), unlike a single average O(1) SKU lookup.
    print(f"Final inventory: {inventory}")



if __name__ == "__main__":
    main()