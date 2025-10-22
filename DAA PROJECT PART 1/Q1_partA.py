def find_min_max(arr, low, high):
    # Base Case 1: Only one element
    if low == high:
        return arr[low], arr[low]

    # Base Case 2: Two elements
    elif high == low + 1:
        if arr[low] < arr[high]:
            return arr[low], arr[high]
        else:
            return arr[high], arr[low]

    else:
        mid = (low + high) // 2
        min1, max1 = find_min_max(arr, low, mid)
        min2, max2 = find_min_max(arr, mid + 1, high)

        
        return min(min1, min2), max(max1, max2)


# ---- Main Program ----
if __name__ == "__main__":
    n = int(input("Enter number of elements: "))
    arr = []

    print("Enter the elements:")
    for i in range(n):
        num = int(input(f"Element {i+1}: "))
        arr.append(num)

    minimum, maximum = find_min_max(arr, 0, n - 1)

    print("\nResults:")
    print(f"Minimum element: {minimum}")
    print(f"Maximum element: {maximum}")

    # ---- Part 2: Recurrence Relation ----
    print("\n--- Part 2: Recurrence Relation Analysis ---")

    print("""
For an array of size n = 2^k:
For n = 1:
    T(1) = 0        

For n = 2:
    T(2) = 1        

For n > 2:
    The array is divided into two halves of size n/2 each
        T(n) = 2T(n/2) + 2

Now, solving the recurrence:

    T(n) = 2T(n/2) + 2
          = 2[2T(n/4) + 2] + 2
          = 4T(n/4) + 6
          = 8T(n/8) + 14
          ...
          = 2^(log2 n - 1) * T(2) + 2(2^(log2 n - 1) - 1)
          = (n/2) * 1 + 2((n/2) - 1)
          = (3n/2) - 2

Therefore:
    T(n) = (3n / 2) - 2
""")

