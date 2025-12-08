# Data Structures

Expand beyond lists and dictionaries. Learn about tuples and sets, and when to use each one.

## New Concepts

**Tuples**: Ordered, unchangeable collections. Use for data that shouldn't be modified.
```python
coordinates = (10, 20)
student_id = (2024, "CS", 1001)
```

**Sets**: Unordered collections with no duplicates. Use for unique items or finding commonalities.
```python
unique_users = {"alice", "bob", "charlie"}
common = set1 & set2  # Intersection
```

## Choosing Data Structures

- **List**: Order matters, can change, duplicates OK → sequences, mutable collections
- **Tuple**: Order matters, can't change, duplicates OK → fixed data, coordinates, IDs
- **Dictionary**: Key-value pairs → looking things up by name or ID
- **Set**: No order, no duplicates → unique items, membership testing

## Problems in This Section

### student_records.py
Design a student database using appropriate structures for each type of data.

### text_analyzer.py
Analyze text to find unique words, frequencies, and patterns. Sets are very useful here.

### event_scheduler.py
Build a calendar that detects conflicts and manages attendees.

## What You're Learning

- When to use each data structure
- How to convert between types (list to set, etc.)
- Working with nested structures
- Set operations (intersection, union, difference)

These structures are fundamental to programming. Understanding when to use each one is more important than memorizing their methods.