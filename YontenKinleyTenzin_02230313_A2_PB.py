# YontenKinleyTenzin_02230313_A2_PB.py
# Practical Assignment 2: Part B
# Sorting Algorithms (Bubble, Insertion, Quick Sort)

def bubble_sort(names):
    """Sort a list of names using Bubble Sort."""
    n = len(names)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if names[j] > names[j + 1]:
                names[j], names[j + 1] = names[j + 1], names[j]
    return names


def insertion_sort(scores):
    """Sort a list of scores using Insertion Sort."""
    for i in range(1, len(scores)):
        key = scores[i]
        j = i - 1
        while j >= 0 and key < scores[j]:
            scores[j + 1] = scores[j]
            j -= 1
        scores[j + 1] = key
    return scores


def quick_sort(prices, count=[0]):
    """Sort a list of book prices using Quick Sort and count recursion."""
    if len(prices) <= 1:
        return prices

    count[0] += 1  # count recursive call
    pivot = prices[0]
    left = [x for x in prices[1:] if x <= pivot]
    right = [x for x in prices[1:] if x > pivot]

    return quick_sort(left, count) + [pivot] + quick_sort(right, count)


def main():
    while True:
        print("\n=== Sorting Algorithms Menu ===")
        print("1. Bubble Sort - Sort Student Names")
        print("2. Insertion Sort - Sort Test Scores")
        print("3. Quick Sort - Sort Book Prices")
        print("4. Exit program")

        choice = input("Enter your choice: ")

        if choice == '1':
            names = ["Kado", "Bobchu", "Zamu", "Nado", "Lemo", "Choki", "Sonam", "Tashi",
                     "Pema", "Ugyen", "Deki", "Phuntsho", "Jigme", "Tshering", "Kinley"]
            print(f"Original: {names}")
            sorted_names = bubble_sort(names.copy())
            print(f"Sorted: {sorted_names}")

        elif choice == '2':
            scores = [78, 45, 92, 67, 88, 54, 73, 82, 91, 59, 76, 85, 48, 93, 71, 89, 57, 80, 69, 62]
            print(f"Original: {scores}")
            sorted_scores = insertion_sort(scores.copy())
            print(f"Sorted: {sorted_scores}")
            print("\nTop 5 Scores:")
            for i, score in enumerate(sorted_scores[-1:-6:-1], 1):
                print(f"{i}. {score}")

        elif choice == '3':
            prices = [450, 230, 678, 125, 890, 320, 540, 610, 710, 450, 200, 350, 900, 100, 280]
            print(f"Original prices: {prices}")
            count = [0]
            sorted_prices = quick_sort(prices.copy(), count)
            print(f"Sorted prices: {sorted_prices}")
            print(f"Recursive calls: {count[0]}")

        elif choice == '4':
            print("Kadrinchey la.... Thank you for using the sorting program!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
