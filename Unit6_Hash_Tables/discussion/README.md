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

## How it Works

A Python dictionary stored each short code as a key and its destination URL as a value. When I inserted a pair, Python ran hash() on the key to produce a number and used that number to choose a bucket in an internal array, then stored the value there. A lookup repeated the same calculation and went straight to the bucket instead of scanning the other entries. Keys had to be unique and immutable, which is why strings worked as short codes. Updating an existing key overwrote its value in place while deleting a key marked its slot as free. On average these operations took O(1) time no matter how many links were stored. A collision occurred when two different keys mapped to the same bucket. Python resolved this with open addressing, which probed for another open slot and it resized the table as it filled to keep collisions rare. I printed hash('C49yX') and hash('2v8Lp') to show the numbers Python computed. These values changed from run to run because Python randomizes string hashes.

## Collisions and Performance

A collision happens when two different short codes map to the same bucket. The table then has to probe for another open slot, so a lookup may check several slots instead of going straight to one. When collisions are rare, lookups stay near O(1) on average. When they are frequent, because the table is nearly full or the hash function spreads keys poorly, lookups slow toward O(n) in the worst case. In a URL shortener, that would mean slower redirects as traffic and stored links grow. Python reduces this risk with a well-mixed hash function and by resizing the table as it fills. My vanity link check was a separate, application-level safeguard since it stopped two users from claiming the same code.

## Design Approach

For this assignment I built a URL shortener around Python dictionaries, since a dictionary is a hash table and a short code lookup is what a hash table does best. The main table maps each short code to a full URL so a redirect is a single O(1) lookup instead of a scan through every stored link. I walked through insert, lookup update and delete in that table, then added three real-world scenarios on top of it.

The first is click analytics. A second dictionary uses the same short codes as keys and stores a counter for each one. A helper checks that the code exists before counting, so a bad code is ignored instead of crashing the program. The second scenario is vanity links. Before registering a custom alias, the helper uses the in operator to see whether the key is already taken. This prevents one user from overwriting another's link. The third is a reverse lookup. A mirror dictionary maps each full URL back to its short code, so the program can detect a duplicate URL in O(1) time and reuse the existing code.

I also improved the print output with before and after snapshots so each result was easy to follow. The Edge Cases section below describes what each test showed. Overall, these updates made the dictionary behavior much clearer to verify and demonstrated how Python handles unexpected inputs safely without crashing.

## Edge Cases

I tested six edge cases and explained each one in the program output. Looking up the missing short code XXXXX with .get() returned a default 404 message, where bracket access would have raised a KeyError. Deleting the same missing code with .pop() and a default returned a message and left the table unchanged, where a plain del would also have raised a KeyError. Assigning to the new code 8wP1m did not fail, because Python inserted a new pair, which showed that assignment works as both an update and an insert.

The helper functions handled three more cases. The record_click function ignored XXXXX because the in check failed, so no counter changed and nothing crashed. The create_vanity_link function rejected C49yX because the key already existed, which protected the original link from being overwritten. The get_or_create_short_code function found pypi.org in the reverse table and returned the existing code 7xR4q instead of creating a second one. The starting data also had two codes, C49yX and 9kM2a, pointing to python.org, so the reverse table kept only the most recent code for that URL.

## Real-World Application

In real-world software, URL shorteners such as Bitly and TinyURL are a natural fit for hash-based key-value lookups, because many users create and visit links at the same time. Mapping short alphanumeric codes to long destination URLs lets a redirect resolve with a single O(1) lookup instead of a sequential search through every stored record. That was the core of my program, where each short code was a key and the destination URL was its value.

The same idea extended to other features, and I built a version of each. A parallel dictionary kept click counts, so every click was a constant-time update on the same short codes. A membership check with the in operator showed instantly whether a custom vanity slug was already taken. This worked as application-level collision avoidance, since two users could never claim the same code. A mirror dictionary mapped each destination URL back to its short code, so the program could detect whether a destination already had a code before creating another one.

Together these features showed how hash tables help applications stay fast as the number of stored links grows. Lookup time depended on the hash computation and not on the size of the data, so a table with five links and a table with five million links would resolve a redirect in about the same time on average. Each feature also relied on the same key-based design, which meant click counts, vanity checks and duplicate detection all stayed constant-time instead of requiring a scan through every record. This is why hash tables suit services where the number of links keeps growing and every redirect needs to feel instant.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Explain how hash tables behave, what collisions are, and how hash tables can improve efficiency.

## Reflection
In this assignment I learned how Python dictionaries work as hash tables by building a URL shortener. I practiced inserts, lookups, updates and deletes. I used the same ideas for click analytics, vanity link checks and a reverse lookup that avoids duplicate URLs. I also learned to handle edge cases safely with .get(), .pop() and the in operator instead of letting a KeyError crash the program. My biggest challenge was that my first update test reassigned a key to the value it already held, so the before and after output looked identical. I fixed it by choosing a new destination URL and printing snapshots of the dictionary before and after each change. A hash table passes each key through a hash function to compute a bucket index, so the value can be found directly instead of scanning every item. That makes lookups, inserts and deletes O(1) on average rather than O(n). A collision happens when two different keys map to the same bucket. Python resolves this with open addressing, probing for another open slot, and it resizes the table as it fills to keep collisions rare and operations fast.

https://github.com/McIvy/cmsc315-discussions/tree/main/Unit6_Hash_Tables/discussion

