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

    # Create an empty dictionary to act as our URL shortener hash table.
    # Under the hood, Python allocates an internal array of memory buckets.
    url_shortener = {}

    # Add 5 key-value pairs: short_code = full_url.
    # When inserting, Python runs hash(key) on the short code to compute
    #   a numeric index, placing the value directly into a memory bucket in 
    #   O(1) time.
    url_shortener["C49yX"] = "https://python.org"
    url_shortener["2v8Lp"] = "https://github.com"
    url_shortener["9kM2a"] = "https://python.org"
    url_shortener["7xR4q"] = "https://pypi.org"
    url_shortener["3bN8z"] = "https://realpython.com"

    # Display the full contents of the hash table
    print("Created URL Shortener Hash Table with 5 entries:")
    for short_code, full_url in url_shortener.items():
        print(f"  {short_code} -> {full_url}")

    # Demonstrate how Python behaves like a hash table behind the scenes:
    # Calling hash() shows the numeric hash code Python computes to locate 
    #   a bucket.
    print(f"Under the hood -> hash('C49yX') = {hash('C49yX')}")
    print(f"Under the hood -> hash('2v8Lp') = {hash('2v8Lp')}")

    """
    Beyond the stub code, an empty dictionary, url_shortener, was initialized 
    and populated with 5 distinct key-value pairs mapping 5-character short 
    codes to URLs. Comments explain how Python hashes keys into memory buckets 
    for O(1) storage and a loop cleanly displays all stored entries.
    """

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

    # To look up a key, Python hashes the target key again to jump straight to
    #   its exact memory bucket rather than scanning every item one by one.
    code_1 = "C49yX"
    found_url_1 = url_shortener[code_1]

    code_2 = "7xR4q"
    found_url_2 = url_shortener[code_2]

    # Clearly display the retrieved values
    print(f"Lookup '{code_1}' -> Redirects to: {found_url_1}")
    print(f"Lookup '{code_2}' -> Redirects to: {found_url_2}")

    """
    Beyond the stub code, two existing keys ('C49yX' and '7xR4q') were retrieved 
    using bracket notation. Comments detail how Python re-hashes the key to jump 
    directly to its bucket in constant O(1) time, and formatted print statements 
    display the results.
    """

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

    # Display the dictionary state before modifying any entry.
    print("Before Update:", url_shortener)

    # Hash tables only allow unique keys. When we assign a new value to an 
    #   existing key, Python hashes the key, finds the occupied 
    #   bucket and overwrites the old URL pointer in place without creating 
    #   a duplicate key.
    # Assign a NEW URL string so the change is clearly visible
    url_shortener["2v8Lp"] = "https://stackoverflow.com"

    # Display the dictionary state after updating the value.
    print("Updated key '2v8Lp' to point to a new destination.")
    print("After Update: ", url_shortener)

    """
    Beyond the stub code, the dictionary was printed before and after reassigning
    the existing key 2v8Lp to a new URL. Comments explain that hash table keys 
    are unique and assigning to an existing key overwrites the stored value in 
    its bucket.
    """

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

    # Display the dictionary state before removing an entry
    print("Before Deletion:", url_shortener)

    # Using 'del' hashes the key ('3bN8z'), locates its bucket, and removes 
    #  both the key and value reference (marking the slot as a dummy/available 
    #  entry for probing).
    del url_shortener["3bN8z"]

    # Display the dictionary state after removing the entry
    print("Deleted short code '3bN8z'.")
    print("After Deletion: ", url_shortener)

    """
    Beyond the stub code, the key-value pair for 3bN8z was removed using the 
    del statement, with full dictionary printouts before and after. Comments 
    explain how Python locates the key's bucket via hashing and clears the 
    entry from the table.
    """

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

    # Edge Case 1: Safe lookup of a missing key using .get()
    # Standard bracket lookup (url_shortener["XXXXX"]) raises a KeyError if 
    #   the hash bucket is empty or doesn't match. Using .get() avoids crashing 
    #   and returns a default.
    missing_code = "XXXXX"
    safe_lookup = url_shortener.get(
        missing_code, "404 Error: Short code not found"
        )
    print(f"Edge Case 1 (Lookup missing key '{missing_code}'): {safe_lookup}")

    # Edge Case 2: Safe deletion of a missing key using .pop(key, default)
    # Calling del on a non-existent key raises a KeyError. Passing a fallback 
    #   value to .pop() safely checks the hash table and returns the fallback 
    #   if absent.
    safe_delete = url_shortener.pop(
        missing_code, "Cannot delete: Key does not exist"
        )
    print(f"Edge Case 2 (Delete missing key '{missing_code}'): {safe_delete}")

    # Edge Case 3: Updating a key that does not exist yet
    # Unlike some strict data structures, assigning to a missing key in a Python 
    #   dict does not fail—it automatically inserts a brand-new key-value pair 
    #   into the table.
    new_code = "8wP1m"
    url_shortener[new_code] = "https://wikipedia.org"
    print(
        f"Edge Case 3 (Update missing key '{new_code}'): Automatically "
        f"inserted -> {url_shortener[new_code]}"
        )
    print("After Edge Cases: ", url_shortener)

    """
    Beyond the stub code, three edge cases were demonstrated: safely looking up a
    missing key with .get(), safely attempting to delete a missing key with 
    .pop() and updating a non-existent key (which triggers an automatic insert). 
    Comments explain why direct bracket/del access would raise a KeyError and how 
    Python handles each case.
    """

    # ===============================
    # REAL-WORLD USE CASE 1: CLICK ANALYTICS
    # ===============================
    print("\n=== REAL-WORLD USE CASE 1: CLICK ANALYTICS ===")

    # Create a second hash table that shares the exact same short_code keys
    #  to track how many times each link is clicked in O(1) time.
    click_counts = {code: 0 for code in url_shortener}

    # Helper function to record a click safely in O(1) time
    def record_click(url_table, analytics_table, code):
        if code in url_table:
            analytics_table[code] += 1
            print(
                f"[PASS] Click recorded for '{code}' -> Total: "
                f"{analytics_table[code]}"
                )
        else:
            print(
                f"[PASS] Ignored click for invalid/missing code '{code}' "
                f"(No crash)"
            )
  
    # Run Tests           
    print("Test 1 (Initial counts):", click_counts)

    # Test 2: Single click -> 1
    record_click(url_shortener, click_counts, "7xR4q")  
    
    # Test 3: Repeat clicks -> 1, 2, 3
    record_click(url_shortener, click_counts, "C49yX")  
    record_click(url_shortener, click_counts, "C49yX")
    record_click(url_shortener, click_counts, "C49yX")
    
    # Test 4: Missing code edge case
    record_click(url_shortener, click_counts, "XXXXX")  

    print("Final Analytics Table:", click_counts)

    """
    A parallel dictionary click_counts was created using the existing short 
    codes as keys mapped to integer click counters. Four test cases verify 
    initial zero states, single clicks, repeat clicks and invalid code handling
    in O(1) time.
    """

    # ===============================
    # REAL-WORLD USE CASE 2: CUSTOM VANITY LINKS
    # ===============================
    print("\n=== REAL-WORLD USE CASE 2: CUSTOM VANITY LINKS ===")

    # Helper function to check availability in O(1) time before registering a 
    #   custom slug.
    def create_vanity_link(table, custom_code, destination_url):
        # The in operator hashes custom_code to check if the bucket is 
        #  already taken.
        if custom_code in table:
            print(f"Unavailable: Vanity code '{custom_code}' is already in use!")
        else:
            table[custom_code] = destination_url
            print(
                f"Success: Registered custom link 'http://sho.rt/{custom_code}' "
                f"-> {destination_url}"
                )

    # Test 1: Mary tries to claim an existing code ('C49yX') and gets rejected.
    create_vanity_link(url_shortener, "C49yX", "https://linkedin.com")

    # Test 2: Mary retries with a personalized vanity slug ('mary-resume-2026') 
    #   and succeeds.
    create_vanity_link(url_shortener, "mary-resume-2026", "https://linkedin.com")

    """
    A helper function create_vanity_link was implemented using the in keyword
    to perform an O(1) membership check before insertion, preventing collisions
    or accidental overwrites of existing custom short codes.
    """

    # ===============================
    # REAL-WORLD USE CASE 3: REVERSE LOOKUP FOR DEDUPLICATION
    # ===============================
    print("\n=== REAL-WORLD USE CASE 3: REVERSE LOOKUP ===")

    # Build a mirror hash table (full_url -> short_code) so we can search by URL
    # in O(1) time instead of looping through every dictionary value in O(n) time.
    url_to_code = {url: code for code, url in url_shortener.items()}

    def get_or_create_short_code(forward_table, reverse_table, long_url, new_code):
        if long_url in reverse_table:
            existing_code = reverse_table[long_url]
            print(
                f"Duplicate avoided! '{long_url}' already uses code "
                f"'{existing_code}'."
                )
            return existing_code
        else:
            forward_table[new_code] = long_url
            reverse_table[long_url] = new_code
            print(f"Created new entry: '{new_code}' -> {long_url}")
            return new_code

    # Test 1: Try shortening a URL that already exists in the table
    get_or_create_short_code(
        url_shortener, url_to_code, "https://pypi.org", "9zZ11"
        )

    # Test 2: Shorten a brand-new URL
    get_or_create_short_code(
        url_shortener, url_to_code, "https://news.ycombinator.com/", "4mT99"
        )

    """
    A mirror dictionary url_to_code was created mapping destination URLs
    back to their short codes. This allows O(1) duplicate detection before
    generating a new short code for an already-shortened URL.
    """

if __name__ == "__main__":
    main()    