# Data Structures & Systems Design Assignment

## Overview

This project implements two core system design and data structure problems:

1. LRU Cache Implementation
2. Event Scheduler System

The goal of this assignment is to demonstrate efficient algorithm design, optimal data structures, and system-level thinking.

---

## Problem 1: LRU Cache

The LRU (Least Recently Used) cache stores a limited number of key-value pairs and removes the least recently used item when the cache reaches its capacity.

### Operations

- get(key)
- put(key, value)

Both operations run in **O(1)** time complexity.

### Data Structures Used

- Hash Map (Dictionary)
- Doubly Linked List

The hash map allows fast lookup, while the doubly linked list maintains the order of recently used elements.

---

## Problem 2: Event Scheduler

The scheduler processes meeting intervals and performs two operations.

### Functions

**can_attend_all(events)**  
Determines if all meetings can be attended without overlap.

**min_rooms_required(events)**  
Calculates the minimum number of meeting rooms needed.

### Approach

The meetings are sorted by time, and a two-pointer technique is used to track overlapping meetings efficiently.

---

## Time Complexity

| Operation | Complexity |
|--------|------------|
| LRU get | O(1) |
| LRU put | O(1) |
| Event Scheduler | O(n log n) |

---

## Space Complexity

| Component | Complexity |
|----------|------------|
| LRU Cache | O(capacity) |
| Scheduler | O(n) |

---

## Future Improvements

- Room assignment system using priority queues
- Thread-safe LRU cache implementation
- Distributed caching for large-scale systems

---

## Project Structure

scheduler-assignment
│
├── lru_cache.py
├── event_scheduler.py
├── main.py
├── explanation.txt
└── README.md


---

## How to Run the Project

1. Install Python
2. Clone the repository
3. Run the program


---

## Author

Sanjivani Tulugu
