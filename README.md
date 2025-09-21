Data Structures Implementation Lab
📌 Chosen Data Structure: Stack (LIFO)
🔹 Overview

A Stack is a Last-In, First-Out (LIFO) data structure. The last element added is the first one removed. Stacks are widely used in enterprise applications such as:

Browser history management (back/forward navigation).

Undo/redo operations in text editors.

Function call management in programming languages.

Parsing and evaluating mathematical expressions.

🔹 Implementation Details

Implemented using Python’s built-in list (list).

Core operations supported:

push(item) → add an element to the top

pop() → remove and return the top element

peek() → view the top element without removing it

is_empty() → check if the stack is empty

size() → return the number of elements

🔹 Complexity Analysis
Operation	Time Complexity	Space Complexity
Push	O(1)	O(1)
Pop	O(1)	O(1)
Peek	O(1)	O(1)
is_empty	O(1)	O(1)
Size	O(1)	O(1)
Storage	—	O(n)
🔹 Unit Tests

Unit tests are implemented in test_stack.py using Python’s built-in unittest framework.
Run the tests with:

python3 -m unittest test_stack.py


Expected output if all tests pass:

.....
----------------------------------------------------------------------
Ran 6 tests in 0.001s

OK
