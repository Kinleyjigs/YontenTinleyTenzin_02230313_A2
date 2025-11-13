# Searching & Sorting Algorithms
## Introduction
This practical assignment aims to demonstrate the implementation of fundamental searching and sorting algorithms using the Python programming language.

The task is divided into two parts:
Part A: Implementation of searching algorithms (Linear Search and Binary Search).
Part B: Implementation of sorting algorithms (Bubble Sort, Insertion Sort, and Quick Sort).

The objective of this practical is to help understand how different algorithms work, how data is searched or sorted in a list, and how their performance varies depending on the type of data and approach used.


## Part A: Searching Algorithms Implementation
### Overview
Part A of this assignment is about learning how to find data in a list using two searching methods Linear Search and Binary Search.
The program lets the user choose between searching for a Student ID or a Test Score. It then shows whether the value is found, its position in the list, and how many comparisons were made. Linear Search works on unsorted lists, while Binary Search works on sorted lists and is faster.

**Menu Screenshot:**

![alt text](image1.png)

1. Linear Search
Purpose: To find a target Student ID from a list of IDs.
Logic: Checks each element in the list one by one until the target is found or the end of the list is reached.
Complexity:
Time: O(n)
Space: O(1)
Output Screenshot:

2. Binary Search
Purpose: To find a specific test score from a sorted list.
Logic: Repeatedly divides the search range in half until the target is found.
Note: The list must be sorted before performing binary search.
Complexity:
Time: O(log n)
Space: O(1)

**Output Screenshot:**

![alt text](image3.png)

**Exit Screenshot:**

![alt text](image4.png)

## Part B: Sorting Algorithms Implementation
### Overview
Part B of this assignment is about learning how to arrange data in order using three sorting methods Bubble Sort, Insertion Sort, and Quick Sort.
The program allows the user to choose which sorting method to use. It then displays the original list and the sorted list. For Insertion Sort, the program also shows the top 5 scores, and for Quick Sort, it shows how many recursive calls were made.

**Menu Screenshot:**

![alt text](image5.png)

### Bubble Sort
Purpose: To arrange student names in alphabetical order.
Logic: Repeatedly compares two names and swaps them if they are in the wrong order until the entire list is sorted.
Complexity:
Time: O(n²)
Space: O(1)

**Output Screenshot:**

![alt text](image6.png)

### Insertion Sort
Purpose: To arrange test scores in ascending order.
Logic: Inserts each score into its correct position among the already sorted part of the list.
Complexity:
Time: O(n²)
Space: O(1)

**Output Screenshot:**

![alt text](image7.png)

### Quick Sort
Purpose: To sort book prices in ascending order.
Logic: Selects a pivot element, then divides the list into smaller and larger parts and sorts them recursively.
Complexity:
Time: O(n log n) on average
Space: O(log n)

**Output Screenshot:**

![alt text](image8.png)

**Exit Screenshot:**

![alt text](image9.png)

## Conclusion
This assignment helped me learn how searching and sorting algorithms work and how they are used to manage data in a program. I understood how Linear and Binary Search find data differently, and how Bubble Sort, Insertion Sort, and Quick Sort arrange data in order. It also showed me how each algorithm has its own speed and use, depending on the type of data and situation.

### Code Snippets

[Part A Code](https://github.com/Kinleyjigs/YontenTinleyTenzin_02230313_A2/blob/main/YontenKinleyTenzin_02230313_A2_PA.py)

[Part B Code](https://github.com/Kinleyjigs/YontenTinleyTenzin_02230313_A2/blob/main/YontenKinleyTenzin_02230313_A2_PB.py)


