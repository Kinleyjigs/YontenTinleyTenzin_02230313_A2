# YontenKinleyTenzin_02230313_A2_PA.py
# Practical Assignment 2: Part A
# Searching Algorithms (Linear and Binary Search)

def linear_search(student_ids, target):
    """Search for target student ID using Linear Search."""
    comparisons = 0
    for i in range(len(student_ids)):
        comparisons += 1
        if student_ids[i] == target:
            return i + 1, comparisons  
    return -1, comparisons


def binary_search(scores, target):
    """Search for target score using Binary Search."""
    low = 0
    high = len(scores) - 1
    comparisons = 0

    while low <= high:
        comparisons += 1
        mid = (low + high) // 2
        if scores[mid] == target:
            return mid + 1, comparisons
        elif scores[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, comparisons


def main():
    student_ids = [1001, 1005, 1002, 1008, 1003, 1010, 1004, 1009, 1007, 1012,
                   1011, 1013, 1014, 1015, 1016, 1017, 1018, 1019, 1020, 1021]

    sorted_scores = [45, 52, 58, 63, 67, 72, 75, 78, 82, 85, 88, 90, 92, 95, 98, 100, 102, 105, 110, 120]

    while True:
        print("\n=== Searching Algorithms Menu ===")
        print("1. Linear Search - Find Student ID")
        print("2. Binary Search - Find Score")
        print("3. Exit program")

        choice = input("Enter your choice: ")

        if choice == '1':
            print(f"Student IDs: {student_ids}")
            target = int(input("Enter Student ID to search: "))
            pos, comp = linear_search(student_ids, target)
            if pos != -1:
                print(f"Result: Student ID {target} found at position {pos}")
            else:
                print("Student ID not found.")
            print(f"Comparisons made: {comp}")

        elif choice == '2':
            print(f"Sorted Scores: {sorted_scores}")
            target = int(input("Enter Score to search: "))
            pos, comp = binary_search(sorted_scores, target)
            if pos != -1:
                print(f"Result: Score {target} found at position {pos}")
            else:
                print("Score not found.")
            print(f"Comparisons made: {comp}")

        elif choice == '3':
            print("Kadrinchey la...Thank you for using the search program!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
