def find_peak(A):
    low = 0
    high = len(A) - 1

    while low < high:
        mid = (low + high) // 2

        # Compare middle element with its right neighbor
        if A[mid] < A[mid + 1]:
            # Peak lies to the right
            low = mid + 1
        else:
            # Peak lies to the left or at mid
            high = mid

    
    return low


# ---- Main program ----
if __name__ == "__main__":
    n = int(input("Enter number of elements in the array: "))
    A = []

    print("Enter the distinct elements of the unimodal array:")
    for i in range(n):
        A.append(float(input(f"A[{i+1}] = ")))

    peak_index = find_peak(A)
    print(f"\nThe peak is at index {peak_index} (0-based), with value {A[peak_index]}")