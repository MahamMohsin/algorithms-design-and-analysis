#EXERCISE 1

def median_rec(A, B, left, right, n):
    i = (left + right) // 2
    j = n - i

    A_left = A[i - 1] if i > 0 else float('-inf')
    A_right = A[i] if i < n else float('inf')
    B_left = B[j - 1] if j > 0 else float('-inf')
    B_right = B[j] if j < n else float('inf')

    if A_left <= B_right and B_left <= A_right:
        if (2 * n) % 2 == 1:
            return min(A_right, B_right)
        else:
            return (max(A_left, B_left) + min(A_right, B_right)) / 2

    elif A_left > B_right:
        return median_rec(A, B, left, i - 1, n)
    else:
        return median_rec(A, B, i + 1, right, n)


def find_median(A, B):
    n = len(A)
    if n > len(B):
        A, B = B, A
        n = len(A)
    return median_rec(A, B, 0, n, n)


A = [1, 5, 9, 13, 17, 20, 22, 28, 30, 40]
B = [2, 6, 8, 10, 12, 14, 18, 21, 25, 35]

print("Median:", find_median(A, B))
